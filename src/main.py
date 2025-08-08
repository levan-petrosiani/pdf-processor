import os
import argparse
import pandas as pd
from dotenv import load_dotenv
import logging
from pdf_summary import (
    extract_text_and_tables,
    split_text_into_chunks,
    summarize_text,
    save_as_markdown,
    clean_table,
)

logging.getLogger("pdfminer").setLevel(logging.ERROR)
os.environ["PYTHONWARNINGS"] = "ignore"
os.environ["JAVA_TOOL_OPTIONS"] = "-Djava.util.logging.config.file=logging.properties"

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable not set.")
        return

    # Set up argument parser
    parser = argparse.ArgumentParser(description="Summarize a PDF file using AI.")
    parser.add_argument("pdf_path", type=str, help="Path to the PDF file.")
    args = parser.parse_args()

    # --- Define file paths ---
    pdf_path = args.pdf_path
    pdf_filename = os.path.basename(pdf_path)
    output_filename = os.path.splitext(pdf_filename)[0] + "_summary.md"
    
    # Ensure output directory exists
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, output_filename)

    # --- Main Workflow ---
    # 1. Extract text and tables
    raw_text, tables = extract_text_and_tables(pdf_path)
    if not raw_text:
        print("Could not extract text from the PDF. Exiting.")
        return

    # 2. Filter out empty or malformed tables
    valid_tables = [table for table in tables if isinstance(table, pd.DataFrame) and not table.empty]
    print(f"Filtered down to {len(valid_tables)} valid tables.")
    for i, table in enumerate(valid_tables):
        valid_tables[i] = clean_table(table)  # Clean the table in place
        print(f"Cleaned Table {i+1} shape: {valid_tables[i].shape}")


    # 3. Summarize the text
    summary = summarize_text([raw_text])  # Pass as a list for consistency

    # 4. Save the results to a markdown file
    save_as_markdown(summary, valid_tables, output_path)


if __name__ == "__main__":
    main()