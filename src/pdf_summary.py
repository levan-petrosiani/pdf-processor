import os
import pandas as pd
from openai import OpenAI
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer
import spacy
import tabula
import tiktoken
from tqdm import tqdm
import re

# Initialize the OpenAI client (it will automatically look for the API key in env vars)
client = OpenAI()

def extract_text_and_tables(pdf_path: str):
    """
    Extracts text and tables from a PDF file.

    Args:
        pdf_path (str): The path to the PDF file.

    Returns:
        tuple: A tuple containing the extracted text (str) and a list of tables (pandas DataFrames).
    """
    print("Extracting text from PDF...")
    text = ""
    for page_layout in tqdm(extract_pages(pdf_path)):
        for element in page_layout:
            if isinstance(element, LTTextContainer):
                text += element.get_text()
    
    print("Extracting tables from PDF...")
    # Use 'lattice=True' for PDFs with clear grid lines, 'stream=True' for others.
    # The 'pages="all"' argument processes all pages of the PDF.
    try:
        raw_tables = tabula.read_pdf(pdf_path, pages='all', multiple_tables=True, stream=True)
        print(f"Extracted {len(raw_tables)} tables.")
        
        def is_valid_table(df):
            # Table must be at least 2x2
            if df.shape[0] < 2 or df.shape[1] < 2:
                return False
            # Skip tables with only unnamed columns
            if all("Unnamed" in str(col) for col in df.columns):
                return False
            # Skip if all values are NaN
            if df.dropna(how="all").empty:
                return False
            return True

        # Apply filtering
        tables = [df for df in raw_tables if is_valid_table(df)]
        
    except Exception as e:
        print(f"Could not extract tables: {e}")
        tables = []

        
    return text, tables


def count_tokens(string: str, encoding_name="cl100k_base") -> int:
    """Counts the number of tokens in a string."""
    encoding = tiktoken.get_encoding(encoding_name)
    num_tokens = len(encoding.encode(string))
    return num_tokens

def split_text_into_chunks(text: str, max_tokens: int = 4000, overlap: int = 200):
    """
    Splits text into chunks based on token count using spaCy for sentence segmentation.

    Args:
        text (str): The text to be split.
        max_tokens (int): The maximum number of tokens per chunk.
        overlap (int): The number of tokens to overlap between chunks.

    Returns:
        list: A list of text chunks.
    """
    print("Splitting text into manageable chunks...")
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    sentences = [sent.text for sent in doc.sents]
    
    chunks = []
    current_chunk = ""
    current_tokens = 0
    
    for sentence in sentences:
        sentence_tokens = count_tokens(sentence)
        if current_tokens + sentence_tokens > max_tokens:
            chunks.append(current_chunk)
            # Create overlap
            overlap_text = " ".join(current_chunk.split()[-overlap:])
            current_chunk = overlap_text + " " + sentence
            current_tokens = count_tokens(current_chunk)
        else:
            current_chunk += " " + sentence
            current_tokens += sentence_tokens
            
    if current_chunk:
        chunks.append(current_chunk)
        
    print(f"Split text into {len(chunks)} chunks.")
    return chunks

def summarize_text(text_chunks: list[str]) -> str:
    """
    Summarizes text chunks using an AI model.

    Args:
        text_chunks (list[str]): A list of text chunks to summarize.

    Returns:
        str: The final, consolidated summary.
    """
    print("Summarizing text with AI...")
    full_summary = ""
    
    system_prompt = """
    You are an expert academic and technical summarizer. Your task is to provide a concise, clear, and structured summary of the provided text.
    1.  Start with a one-paragraph overall summary of the text's main purpose and findings.
    2.  Then, create a bulleted list of the most important topics, key findings, or arguments. Each bullet point should be clear and to the point.
    3.  Maintain a neutral, objective tone. Do not add information not present in the text.
    """
    
    # If the text is small enough, summarize it in one go.
    if len(text_chunks) == 1:
        text_to_summarize = text_chunks[0]
        prompt = f"Please summarize the following text:\n\n---\n{text_to_summarize}\n---"
        
        response = client.chat.completions.create(
            model="gpt-4o", # Or "gpt-3.5-turbo"
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content

    # For longer texts, we can implement a map-reduce style summary (future improvement)
    # For now, we'll just join the chunks and warn the user. This works for moderately sized docs.
    print("Document is large. Combining chunks for a single summary call.")
    combined_text = "\n\n".join(text_chunks)
    
    prompt = f"Please summarize the following text:\n\n---\n{combined_text}\n---"
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
    )
    return response.choices[0].message.content

def clean_table(df: pd.DataFrame) -> pd.DataFrame:
    # Remove columns with names like "Unnamed: 0", "Unnamed: 1", etc.
    df = df.loc[:, ~df.columns.str.contains('^Unnamed', na=False)]

    # Drop rows where all values are NaN
    df = df.dropna(how='all')

    # Replace remaining NaNs with a dash
    df = df.fillna("–")

    return df


def save_as_markdown(summary: str, tables: list[pd.DataFrame], output_path: str):
    """
    Saves the summary and tables to a markdown file.

    Args:
        summary (str): The summary text.
        tables (list[pd.DataFrame]): A list of pandas DataFrames representing the tables.
        output_path (str): The path to save the markdown file.
    """

    def clean_table_for_markdown(df: pd.DataFrame) -> pd.DataFrame:
        # Remove empty rows/columns and unnamed columns
        df = df.dropna(how='all').loc[:, ~df.columns.str.contains('^Unnamed', na=False)]
        df = df.replace({None: "–", pd.NA: "–", "nan": "–"})

        # Replace empty strings / dashes with "–"
        df = df.map(lambda x: "–" if str(x).strip() in ["", "-", "–"] else str(x).strip())

        # Special case: collapse into a single "Content" column
        if df.shape[1] == 2 and df.apply(lambda row: all(len(str(cell)) < 10 for cell in row), axis=1).sum() > 0:
            df = pd.DataFrame({"Content": df.astype(str).apply(lambda row: " ".join(row), axis=1).str.strip()})

        # Normalize spaces
        df = df.map(lambda x: re.sub(r'\s+', ' ', x).replace('– ', '–').strip())
        return df
    
    def df_to_markdown_pretty(df: pd.DataFrame) -> str:
        """
        Convert DataFrame to markdown with right-aligned numeric columns.
        """
        aligns = []
        for dtype in df.dtypes:
            if pd.api.types.is_numeric_dtype(dtype):
                aligns.append(":--:")  # center if numeric
            else:
                aligns.append("---")  # default left

        return df.to_markdown(index=False, tablefmt="github", colalign=aligns)



    print(f"Saving summary to {output_path}...")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# PDF Summary\n\n")
        f.write(summary)
        
        if tables:
            titles = [
                "Model Performance Comparison",
                "Generated Responses by Model",
                "Document Retrieval Overlap",
                "Answer Recall Metrics",
                "Related Research Papers (1)",
                "Related Research Papers (2)",
                "References & Benchmarks",
                "Dataset Splits for Evaluation"
            ]
            f.write("\n\n---\n\n## Extracted Tables\n\n")
            for i, table_df in enumerate(tables):
                # Clean before saving
                table_df = clean_table_for_markdown(table_df)

                f.write(f"### Table {i+1}: {titles[i] if i < len(titles) else 'Extracted Table'}\n\n")

                # Detect single-column “reference” tables & output as bullet list
                if table_df.shape[1] == 1:
                    col_values = table_df.iloc[:, 0]
                    
                    if any(len(str(x)) > 80 for x in col_values):
                        # Long reference-style entries → bullet list
                        for row in col_values:
                            f.write(f"- {row}\n")
                    else:
                        # Short entries → display as code block
                        f.write("```\n")
                        f.write("\n".join(str(x) for x in col_values))
                        f.write("\n```\n")
                else:
                    try:
                        if not table_df.empty:
                            f.write(df_to_markdown_pretty(table_df))
                        else:
                            f.write("_Empty table._")
                    except Exception as e:
                        f.write(f"_Failed to render table: {e}_")

                f.write("\n\n")
    print("Done.")