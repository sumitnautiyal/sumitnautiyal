<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Pixelify+Sans&size=20&pause=2200&color=E0862F&center=true&vCenter=true&width=760&height=44&lines=I+like+building+data+pipelines.;SELECT+*+FROM+games+WHERE+completion+%3C+100+--+goal%3A+0+rows" alt="I like building data pipelines." />
  <img src="assets/pixel_pipeline.svg" alt="Pixel data pipeline: records leave a server, a bad record is dropped at a checkpoint, and clean records flow into growing crops" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/sumit-nautiyal"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://thecsjourney.com"><img src="https://img.shields.io/badge/Website-000000?style=for-the-badge&logo=About.me&logoColor=white" alt="Website" /></a>
  <a href="mailto:nausumit@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
</p>

### About Me

I build data pipelines and integrations. Before my M.S. in Computer Science (AI) at Binghamton University, I was technical lead for commerce platforms at Schneider Electric and led the integration team at Rahi Systems. Right now I build large-scale data pipelines for academic studies, from collection and modeling to LLM classification and statistical analysis.

I build small tools for my own bad habits: Tab Stash because I keep 50 tabs open, Epoch Focus because the new-tab page kept distracting me.

---

### Tech Stack & Tools

<div align="center">

| **Data & Integration** | **Enterprise Systems** | **Engineering & Infra** | **Applied AI, Data Science & Statistics** |
|:---:|:---:|:---:|:---:|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) <br> ![SQL / PostgreSQL](https://img.shields.io/badge/SQL_/_PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white) <br> ![Apache Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=flat&logo=apachekafka&logoColor=white) <br> ![RabbitMQ](https://img.shields.io/badge/RabbitMQ-FF6600?style=flat&logo=rabbitmq&logoColor=white) <br> ![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat&logo=duckdb&logoColor=black) <br> ![Parquet](https://img.shields.io/badge/Parquet-50ABF1?style=flat&logo=apacheparquet&logoColor=white) <br> ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat&logo=redis&logoColor=white) <br> ![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?style=flat&logo=elasticsearch&logoColor=white) | ![NetSuite](https://img.shields.io/badge/NetSuite-1A3D6D?style=flat) <br> ![SAP](https://img.shields.io/badge/SAP-0FAAFF?style=flat&logo=sap&logoColor=white) <br> ![ERPNext](https://img.shields.io/badge/ERPNext-0089FF?style=flat) <br> ![Adobe Commerce (Magento 2)](https://img.shields.io/badge/Adobe_Commerce_(Magento_2)-EE672F?style=flat&logo=magento&logoColor=white) <br> ![Spryker](https://img.shields.io/badge/Spryker-EC008C?style=flat) <br> ![Stibo MDM](https://img.shields.io/badge/Stibo_MDM-2B2B2B?style=flat) | ![PHP 8](https://img.shields.io/badge/PHP_8-777BB4?style=flat&logo=php&logoColor=white) <br> ![Rust](https://img.shields.io/badge/Rust-000000?style=flat&logo=rust&logoColor=white) <br> ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white) <br> ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white) <br> ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white) <br> ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat&logo=kubernetes&logoColor=white) <br> ![Google Cloud (GKE)](https://img.shields.io/badge/Google_Cloud_(GKE)-4285F4?style=flat&logo=googlecloud&logoColor=white) <br> ![AWS S3](https://img.shields.io/badge/AWS_S3-569A31?style=flat&logo=amazons3&logoColor=white) <br> ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white) | ![Llama 3.3](https://img.shields.io/badge/Llama_3.3-0467DF?style=flat&logo=meta&logoColor=white) <br> ![Batch LLM classification](https://img.shields.io/badge/Batch_LLM_classification-6E40C9?style=flat) <br> ![Cohen's kappa](https://img.shields.io/badge/Cohen's_kappa-5A4FCF?style=flat) <br> ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat&logo=jupyter&logoColor=white) <br> ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white) <br> ![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat&logo=ollama&logoColor=white) <br> ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white) |

</div>

---

### Featured Projects

| Project | Tech Stack | Description |
| :--- | :--- | :--- |
| **Commerce Integration Hub** | `PHP` `RabbitMQ` `PHPUnit` | Event-driven middleware that syncs a storefront through swappable NetSuite, SAP and ERPNext adapters. The outbound ERP calls are stubbed. <br> [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/commerce-integration-hub) |
| **Cross-Platform Toxicity Analytics** | `Python` `Faktory` `TimescaleDB` `FastAPI` `React` | Crawlers collected 12M+ posts and comments from 4chan, Reddit, Bluesky and Mastodon. A dashboard shows Perspective API toxicity scores for 229K of them. Course project; write-up coming. |
| **RAG Pipeline** | `Python` `FAISS` `Ollama` `FastAPI` | Local retrieval-augmented generation with an evaluation harness for hit rate, MRR and faithfulness. <br> [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/rag_pipeline_revision) |
| **Hashassin** | `Rust` `Tokio` | Rainbow-table password cracker (MD5, SHA-256, SHA3-512, scrypt), extended into a client-server service with a length-prefixed binary protocol. Two-person course project that I led and wrote most of the code for. <br> [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/hashassin_rust_architecture) |
| **Epoch Focus** | `JavaScript` `Firefox Extension` | A new-tab page that shows one quote and makes no network requests. <br> [![Mozilla](https://img.shields.io/badge/Firefox-Addon-FF7139)](https://addons.mozilla.org/en-US/firefox/addon/epoch-focus/) [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/epoch-focus) |
| **Epoch Light** | `Firefox Theme` | A light, low-contrast theme that matches Epoch Focus. <br> [![Mozilla](https://img.shields.io/badge/Firefox-Addon-FF7139)](https://addons.mozilla.org/en-US/firefox/addon/epoch-light/) [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/epoch-theme) |
| **Tab Stash Minimal** | `JavaScript` `Firefox Extension` | Copies your open tabs as a Markdown list and can close them. <br> [![Mozilla](https://img.shields.io/badge/Firefox-Addon-FF7139)](https://addons.mozilla.org/en-US/firefox/addon/tab-stash-minimal/) [![Repo](https://img.shields.io/badge/GitHub-Repo-blue)](https://github.com/sumitnautiyal/tab-stash) |

---

### Publication

- [Estimating torque-speed characteristic of three-phase induction motor operating under unbalance supply](https://ieeexplore.ieee.org/document/6780144). IEEE Xplore, NUICONE 2013.

### Side quest

I try to 100% the games I play and keep a log of completion stats on [thecsjourney.com](https://thecsjourney.com). In my free time I look into game engines and low-level systems programming.

---

<p align="center"><img src="github-metrics.svg" alt="Contribution calendar and most used languages" /></p>
