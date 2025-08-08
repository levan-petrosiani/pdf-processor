# PDF Summary

The text discusses the development and evaluation of Retrieval-Augmented Generation (RAG) models for knowledge-intensive natural language processing (NLP) tasks. These models combine pre-trained parametric memory (a seq2seq model) with non-parametric memory (a dense vector index of Wikipedia) to improve performance on tasks that require access to external knowledge. The study finds that RAG models outperform traditional parametric-only models and task-specific architectures in open-domain question answering and other knowledge-intensive tasks, generating more specific, diverse, and factual language.

- **Purpose and Findings**: The main purpose is to enhance NLP models' performance on knowledge-intensive tasks by integrating retrieval mechanisms. RAG models outperform existing models in open-domain QA and generate more factual and diverse language.
  
- **RAG Model Structure**: Combines a pre-trained seq2seq model with a dense vector index of Wikipedia, accessed via a neural retriever.

- **Comparison of RAG Formulations**: Two formulations are compared: one using the same retrieved passages for the entire sequence and another allowing different passages per token.

- **Performance**: RAG models set state-of-the-art results on several open-domain QA tasks and outperform parametric-only models in language generation tasks.

- **Benefits of RAG Models**: They address limitations of pre-trained models by allowing knowledge to be revised and expanded, and by providing more factual and diverse outputs.

- **Training and Evaluation**: RAG models are fine-tuned on various tasks, showing improved performance over extractive approaches and demonstrating the ability to update knowledge by replacing non-parametric memory.

- **Applications**: RAG models are applicable to a wide range of tasks, including question answering, fact verification, and question generation, showing promise for future research in combining parametric and non-parametric memories.

---

## Extracted Tables

### Table 1: Model Performance Comparison

|          Model |   NQ |       TQA |   WQ |   CT |
|----------------|------|-----------|------|------|
| T5-11B [52]    | 34.5 | - /50.1   | 37.4 | –    |
| T5-11B+SSM[52] | 36.6 | - /60.5   | 44.7 | –    |
| REALM [20]     | 40.4 | - / -     | 40.7 | 46.8 |
| DPR [26]       | 41.5 | 57.9/ -   | 41.1 | 50.6 |
| RAG-Token      | 44.1 | 55.2/66.1 | 45.5 | 50.0 |
| RAG-Seq.       | 44.5 | 56.8/68.0 | 45.2 | 52.2 |

### Table 2: Generated Responses by Model

- –?BART The middle ear is the part of the ear between the middle ear and the nose.
- define middle –
- –RAG-T The middle ear is the portion of the ear internal to the eardrum.
- ear –
- MS- RAG-S The middle ear includes the tympanic cavity and the three ossicles.
- MARCO –
- what currency BART The currency needed in Scotland is Pound sterling.
- needed in RAG-T Pound is the currency needed in Scotland.
- scotland RAG-S The currency needed in Scotland is the pound sterling.
- –?BART This state has the largest number of counties in the U.S.
- Jeopardy Washington RAG-T It’s the only U.S. state named for a U.S. president
- Question RAG-S It’s the state where you’ll find Mount Rainier National Park
- Gener –
- –*BART This epic poem by Dante is divided into 3 parts: the Inferno, the Purgatorio & the Purgatorio
- -ation The Divine –
- –RAG-T Dante’s "Inferno" is the first part of this epic poem
- Comedy –
- –RAG-S This 14th century work is divided into 3 sections: "Inferno", "Purgatorio" & "Paradiso"
- For 2-way classification, we compare against Thorne and Vlachos [57], who train RoBERTa [35] –
- to classify the claim as true or false given the gold evidence sentence. RAG achieves an accuracy –
- nowithin 2.7% of this model, despite being supplied with only the claim and retrieving its own evidence. –
- We also analyze whether documents retrieved by RAG correspond to documents annotated as gold –


### Table 3: Document Retrieval Overlap

- by RAG and gold evidence annotations. We find that the top retrieved document is from a gold article of
- in 71% of cases, and a gold article is present in the top 10 retrieved articles in 90% of cases. ”
- –A
- –Farew
- 4.5 Additional Results ell
- –to
- –Arm
- Generation Diversity Section 4.3 shows that RAG models are more factual and specific than s


### Table 4: Answer Recall Metrics

```
41.5 32.1
44.1 36.6
```


### Table 5: Related Research Papers (1)

- //arxiv.org/abs/2002.08909.
- Tatsunori B Hashimoto, Kelvin Guu, Yonatan Oren, and Percy S Liang. A
- retrieve-and-edit framework for predicting structured outputs. In S. Bengio,
- H. Wallach, H. Larochelle, K. Grauman, N. Cesa-Bianchi, and R. Garnett, ed-
- itors, Advances in Neural Information Processing Systems 31, pages 10052–
- 10062. Curran Associates, Inc., 2018. URL http://papers.nips.cc/paper/
- 8209-a-retrieve-and-edit-framework-for-predicting-structured-outputs.
- pdf.
- Nabil Hossain, Marjan Ghazvininejad, and Luke Zettlemoyer. Simple and effective retrieve-
- edit-rerank text generation. In Proceedings of the 58th Annual Meeting of the Association for
- Computational Linguistics, pages 2532–2538, Online, July 2020. Association for Computa-
- tional Linguistics. doi: 10.18653/v1/2020.acl-main.228. URL https://www.aclweb.org/
- anthology/2020.acl-main.228.
- Jeff Johnson, Matthijs Douze, and Hervé Jégou. Billion-scale similarity search with gpus. arXiv
- preprint arXiv:1702.08734, 2017. URL https://arxiv.org/abs/1702.08734.
- Mandar Joshi, Eunsol Choi, Daniel Weld, and Luke Zettlemoyer. TriviaQA: A Large Scale
- Distantly Supervised Challenge Dataset for Reading Comprehension. In Proceedings of the
- 55th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers),
- pages 1601–1611, Vancouver, Canada, July 2017. Association for Computational Linguistics.
- doi: 10.18653/v1/P17-1147. URL https://www.aclweb.org/anthology/P17-1147.
- Armand Joulin and Tomas Mikolov. Inferring algorithmic patterns with stack-
- augmented recurrent nets. In Proceedings of the 28th International Conference on
- Neural Information Processing Systems - Volume 1, NIPS’15, page 190–198, Cam-
- bridge, MA, USA, 2015. MIT Press. URL https://papers.nips.cc/paper/
- 5857-inferring-algorithmic-patterns-with-stack-augmented-recurrent-nets
- Vladimir Karpukhin, Barlas Oguz, Sewon Min, Ledell Wu, Sergey Edunov, Danqi Chen, and
- Wen-tau Yih. Dense passage retrieval for open-domain question answering. arXiv preprint
- arXiv:2004.04906, 2020. URL https://arxiv.org/abs/2004.04906.
- Urvashi Khandelwal, Omer Levy, Dan Jurafsky, Luke Zettlemoyer, and Mike Lewis. Generaliza-
- tion through memorization: Nearest neighbor language models. In International Conference on
- Learning Representations, 2020. URL https://openreview.net/forum?id=HklBjCEKvH.
- Diederik P. Kingma and Jimmy Ba. Adam: A method for stochastic optimization. In Yoshua
- Bengio and Yann LeCun, editors, 3rd International Conference on Learning Representations,
- ICLR 2015, San Diego, CA, USA, May 7-9, 2015, Conference Track Proceedings, 2015. URL
- http://arxiv.org/abs/1412.6980.
- Tom Kwiatkowski, Jennimaria Palomaki, Olivia Redfield, Michael Collins, Ankur Parikh,


### Table 6: Related Research Papers (2)

- anthology/P19-1612.
- Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed,
- Omer Levy, Veselin Stoyanov, and Luke Zettlemoyer. BART: Denoising sequence-to-sequence
- pre-training for natural language generation, translation, and comprehension. arXiv preprint
- arXiv:1910.13461, 2019. URL https://arxiv.org/abs/1910.13461.
- Jiwei Li, Michel Galley, Chris Brockett, Jianfeng Gao, and Bill Dolan. A diversity-promoting
- objective function for neural conversation models. In Proceedings of the 2016 Conference of the
- North American Chapter of the Association for Computational Linguistics: Human Language
- Technologies, pages 110–119, San Diego, California, June 2016. Association for Computational
- Linguistics. doi: 10.18653/v1/N16-1014. URL https://www.aclweb.org/anthology/
- N16-1014.
- Margaret Li, Jason Weston, and Stephen Roller. Acute-eval: Improved dialogue evaluation
- with optimized questions and multi-turn comparisons. ArXiv, abs/1909.03087, 2019. URL
- https://arxiv.org/abs/1909.03087.
- Hairong Liu, Mingbo Ma, Liang Huang, Hao Xiong, and Zhongjun He. Robust neural machine
- translation with joint textual and phonetic embedding. In Proceedings of the 57th Annual
- Meeting of the Association for Computational Linguistics, pages 3044–3049, Florence, Italy,
- July 2019. Association for Computational Linguistics. doi: 10.18653/v1/P19-1291. URL
- https://www.aclweb.org/anthology/P19-1291.
- Peter J. Liu*, Mohammad Saleh*, Etienne Pot, Ben Goodrich, Ryan Sepassi, Lukasz Kaiser,
- and Noam Shazeer. Generating wikipedia by summarizing long sequences. In International
- Conference on Learning Representations, 2018. URL https://openreview.net/forum?
- id=Hyg0vbWC-.
- Yury A. Malkov and D. A. Yashunin. Efficient and robust approximate nearest neighbor search
- using hierarchical navigable small world graphs. IEEE Transactions on Pattern Analysis and
- Machine Intelligence, 42:824–836, 2016. URL https://arxiv.org/abs/1603.09320.
- Gary Marcus. The next decade in ai: four steps towards robust artificial intelligence. arXiv
- preprint arXiv:2002.06177, 2020. URL https://arxiv.org/abs/2002.06177.
- Luca Massarelli, Fabio Petroni, Aleksandra Piktus, Myle Ott, Tim Rocktäschel, Vassilis
- Plachouras, Fabrizio Silvestri, and Sebastian Riedel. How decoding strategies affect the
- verifiability of generated text. arXiv preprint arXiv:1911.03587, 2019. URL https:
- //arxiv.org/abs/1911.03587.
- Paulius Micikevicius, Sharan Narang, Jonah Alben, Gregory Diamos, Erich Elsen, David Garcia,
- Boris Ginsburg, Michael Houston, Oleksii Kuchaiev, Ganesh Venkatesh, and Hao Wu. Mixed
- precision training. In ICLR, 2018. URL https://openreview.net/forum?id=r1gs9JgRZ.
- Nikita Moghe, Siddhartha Arora, Suman Banerjee, and Mitesh M. Khapra. Towards exploit-
- ing background knowledge for building conversation systems. In Proceedings of the 2018
- Conference on Empirical Methods in Natural Language Processing, pages 2322–2332, Brus-
- sels, Belgium, October-November 2018. Association for Computational Linguistics. doi:
- 10.18653/v1/D18-1255. URL https://www.aclweb.org/anthology/D18-1255.
- Preksha Nema and Mitesh M. Khapra. Towards a better metric for evaluating question generation
- systems. In Proceedings of the 2018 Conference on Empirical Methods in Natural Language
- Processing, pages 3950–3959, Brussels, Belgium, October-November 2018. Association for
- Computational Linguistics. doi: 10.18653/v1/D18-1429. URL https://www.aclweb.org/
- anthology/D18-1429.
- Tri Nguyen, Mir Rosenberg, Xia Song, Jianfeng Gao, Saurabh Tiwary, Rangan Majumder,


### Table 7: References & Benchmarks

- James H. Thorne and Andreas Vlachos. Avoiding catastrophic forgetting in mitigating model
- biases in sentence-pair classification with elastic weight consolidation. ArXiv, abs/2004.14366,
- 2020. URL https://arxiv.org/abs/2004.14366.
- Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N Gomez,
- Ł ukasz Kaiser, and Illia Polosukhin. Attention is all you need. In I. Guyon, U. V. Luxburg,
- S. Bengio, H. Wallach, R. Fergus, S. Vishwanathan, and R. Garnett, editors, Advances in Neural
- Information Processing Systems 30, pages 5998–6008. Curran Associates, Inc., 2017. URL
- http://papers.nips.cc/paper/7181-attention-is-all-you-need.pdf.
- Ashwin Vijayakumar, Michael Cogswell, Ramprasaath Selvaraju, Qing Sun, Stefan Lee, David
- Crandall, and Dhruv Batra. Diverse beam search for improved description of complex scenes.
- AAAI Conference on Artificial Intelligence, 2018. URL https://www.aaai.org/ocs/index
- php/AAAI/AAAI18/paper/view/17329.
- Alex Wang, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel Bowman.
- GLUE: A multi-task benchmark and analysis platform for natural language understanding.
- In Proceedings of the 2018 EMNLP Workshop BlackboxNLP: Analyzing and Interpreting
- Neural Networks for NLP, pages 353–355, Brussels, Belgium, November 2018. Association for
- Computational Linguistics. doi: 10.18653/v1/W18-5446. URL https://www.aclweb.org/
- anthology/W18-5446.
- Alex Wang, Yada Pruksachatkun, Nikita Nangia, Amanpreet Singh, Julian Michael, Felix
- Hill, Omer Levy, and Samuel Bowman. SuperGLUE: A Stickier Benchmark for General-
- Purpose Language Understanding Systems. In H. Wallach, H. Larochelle, A. Beygelzimer,
- F. d\textquotesingle Alché-Buc, E. Fox, and R. Garnett, editors, Advances in Neural Information
- Processing Systems 32, pages 3261–3275. Curran Associates, Inc., 2019. URL https://
- arxiv.org/abs/1905.00537.
- Shuohang Wang, Mo Yu, Xiaoxiao Guo, Zhiguo Wang, Tim Klinger, Wei Zhang, Shiyu Chang,
- Gerry Tesauro, Bowen Zhou, and Jing Jiang. R3: Reinforced ranker-reader for open-domain
- question answering. In Sheila A. McIlraith and Kilian Q. Weinberger, editors, Proceedings of
- the Thirty-Second AAAI Conference on Artificial Intelligence, (AAAI-18), the 30th innovative
- Applications of Artificial Intelligence (IAAI-18), and the 8th AAAI Symposium on Educational
- Advances in Artificial Intelligence (EAAI-18), New Orleans, Louisiana, USA, February 2-7,
- 2018, pages 5981–5988. AAAI Press, 2018. URL https://www.aaai.org/ocs/index
- php/AAAI/AAAI18/paper/view/16712.
- Shuohang Wang, Mo Yu, Jing Jiang, Wei Zhang, Xiaoxiao Guo, Shiyu Chang, Zhiguo Wang,
- Tim Klinger, Gerald Tesauro, and Murray Campbell. Evidence aggregation for answer re-
- ranking in open-domain question answering. In ICLR, 2018. URL https://openreview
- net/forum?id=rJl3yM-Ab.
- Jason Weston, Sumit Chopra, and Antoine Bordes. Memory networks. In Yoshua Bengio
- and Yann LeCun, editors, 3rd International Conference on Learning Representations, ICLR
- 2015, San Diego, CA, USA, May 7-9, 2015, Conference Track Proceedings, 2015. URL
- http://arxiv.org/abs/1410.3916.
- Jason Weston, Emily Dinan, and Alexander Miller. Retrieve and refine: Improved sequence


### Table 8: Dataset Splits for Evaluation

|                         Task |   Train |   Development |    Test |
|------------------------------|---------|---------------|---------|
| Natural Questions            | 79169   | 8758          | 3611    |
| TriviaQA                     | 78786   | 8838          | 11314   |
| WebQuestions                 | 3418    | 362           | 2033    |
| CuratedTrec                  | 635     | 134           | 635     |
| Jeopardy Question Generation | 97392   | 13714         | 26849   |
| MS-MARCO                     | 153726  | 12468         | 101093* |
| FEVER-3-way                  | 145450  | 10000         | 10000   |
| FEVER-2-way                  | 96966   | 6666          | 6666    |

