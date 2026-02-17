# 🌦️ Pipeline ETL de Clima - São Paulo

## 📝 Sobre o Projeto
Este projeto marca meu **primeiro contato prático com o universo da Engenharia de Dados**. O objetivo foi construir um pipeline de dados (ETL) automatizado para coletar informações climáticas da cidade de São Paulo em tempo real.

Anteriormente, eu realizava processos de análise de dados de forma isolada e manual usando apenas Python e Pandas. Com este projeto, pude experimentar como um pipeline funciona em um ambiente de produção real, utilizando orquestração, conteinerização e bancos de dados profissionais.

---

## 🎓 Aprendizado e Referência
Este projeto foi desenvolvido seguindo o excelente tutorial do canal **vbluuiza**:
- **Vídeo Referência:** [
Seu PRIMEIRO Projeto de Engenharia de Dados | ETL com Python, Docker e Airflow](https://www.youtube.com/watch?v=I8qPqbXQBDU&list=WL&index=20)

Durante o desenvolvimento, aprendi conceitos fundamentais que ainda estou aprimorando, como:
- **Orquestração de Tarefas:** Como o Airflow gerencia a ordem e o tempo de execução.
- **Persistência de Dados:** A importância de armazenar dados em bancos relacionais (PostgreSQL) e formatos otimizados (Parquet).
- **Conteinerização com Docker:** Como isolar aplicações para que funcionem em qualquer máquina.
- **Gestão de Ambiente:** Uso do `uv` para pacotes e manipulação de caminhos com `pathlib`.

---

## 🛠️ Tecnologias Utilizadas
- **Python:** Linguagem base para os scripts de ETL.
- **Pandas:** Manipulação e transformação dos dados.
- **Apache Airflow (3.1.7):** Orquestração das tarefas através de DAGs e TaskFlow API.
- **Docker & Docker Compose:** Criação e gestão dos containers (Airflow, Postgres, Redis).
- **PostgreSQL:** Banco de dados relacional para persistência dos registros climáticos.
- **uv:** Ferramenta rápida para gerenciamento de dependências.

---

## ⚙️ Arquitetura do Processo (ETL)

O projeto foi dividido em módulos independentes, todos orquestrados pelo Airflow:

1.  **Extração (`extract`):** Coleta dados brutos no formato JSON diretamente da API OpenWeather.
2.  **Transformação (`transform`):**
    - Limpeza e normalização dos dados brutos.
    - Conversão de tipos (ex: data/hora).
    - Salvamento intermediário em formato **Parquet** (armazenado em volumes do Docker para auditoria).
3.  **Carga (`load`):** Utiliza o SQLAlchemy para ler o arquivo Parquet e persistir as informações na tabela `sp_weather` dentro do banco PostgreSQL no Docker.

### A DAG (`weather_pipeline`)
Configurei a DAG com as seguintes características:
- **Agendamento:** Execução automática a cada 1 hora (`0 */1 * * *`).
- **Resiliência:** Em caso de falha (ex: instabilidade na API), o Airflow está configurado para tentar novamente até 2 vezes com intervalo de 5 minutos.
- **Dependências:** O fluxo segue rigorosamente a ordem `extract >> transform >> load`.

---

