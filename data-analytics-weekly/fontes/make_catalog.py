#!/usr/bin/env python3
"""Gera o catálogo de fontes da Data & Analytics Weekly (CSV)."""
import csv, sys
from urllib.parse import quote_plus

YT = lambda q: "https://www.youtube.com/results?search_query=" + quote_plus(q)
TAG = lambda t: "https://www.youtube.com/hashtag/" + t

# nome, tipo, porte, tema, idioma, url, nota
S = []
def add(nome, tipo, porte, tema, idioma, url, nota=""):
    S.append((nome, tipo, porte, tema, idioma, url, nota))

# ---------- Portais de tecnologia e negócios (grande porte) ----------
for n, u in [
    ("TechCrunch", "https://techcrunch.com"), ("The Verge", "https://www.theverge.com"),
    ("VentureBeat", "https://venturebeat.com"), ("Wired", "https://www.wired.com"),
    ("Ars Technica", "https://arstechnica.com"), ("MIT Technology Review", "https://www.technologyreview.com"),
    ("Reuters Technology", "https://www.reuters.com/technology/"), ("Bloomberg Technology", "https://www.bloomberg.com/technology"),
    ("The Information", "https://www.theinformation.com"), ("Axios (tecnologia)", "https://www.axios.com/technology"),
    ("CNBC Tech", "https://www.cnbc.com/technology/"), ("Fortune (AI)", "https://fortune.com/section/artificial-intelligence/"),
    ("Business Insider (tech)", "https://www.businessinsider.com/tech"), ("Fox Business (tech)", "https://www.foxbusiness.com/technology"),
    ("ZDNET", "https://www.zdnet.com"), ("Engadget", "https://www.engadget.com"),
    ("GeekWire", "https://www.geekwire.com"), ("Financial Times (tech)", "https://www.ft.com/technology"),
]:
    add(n, "portal", "grande", "tecnologia e negócios", "en", u)

# ---------- Imprensa especializada em TI corporativa, dados e IA (médio) ----------
for n, u, t in [
    ("The New Stack", "https://thenewstack.io", "engenharia de software e dados"),
    ("InfoQ", "https://www.infoq.com", "arquitetura, dados e IA"),
    ("The Register", "https://www.theregister.com", "TI corporativa"),
    ("SiliconANGLE / theCUBE", "https://siliconangle.com", "nuvem, dados e IA"),
    ("InfoWorld", "https://www.infoworld.com", "desenvolvimento e dados"),
    ("TechTarget (Data Management)", "https://www.techtarget.com/searchdatamanagement/", "gestão de dados"),
    ("BigDATAwire (HPCwire)", "https://www.hpcwire.com/bigdatawire/", "big data e analytics"),
    ("AIwire (HPCwire)", "https://www.hpcwire.com/aiwire/", "IA corporativa"),
    ("Diginomica", "https://diginomica.com", "software corporativo"),
    ("Solutions Review", "https://solutionsreview.com", "dados, BI e IA (resumos semanais)"),
    ("Constellation Research", "https://www.constellationr.com", "análise de mercado"),
    ("Futurum Group", "https://futurumgroup.com", "análise de mercado"),
    ("Blocks & Files", "https://www.blocksandfiles.com", "armazenamento e dados"),
    ("TechRepublic", "https://www.techrepublic.com", "TI corporativa"),
    ("eWeek", "https://www.eweek.com", "TI corporativa"),
    ("CIO.com", "https://www.cio.com", "liderança de TI"),
    ("Computerworld", "https://www.computerworld.com", "TI corporativa"),
    ("Techzine", "https://www.techzine.eu", "TI corporativa (Europa)"),
    ("RTInsights", "https://www.rtinsights.com", "analytics em tempo real"),
    ("The Decoder", "https://the-decoder.com", "IA"),
    ("MarkTechPost", "https://www.marktechpost.com", "pesquisa em IA"),
    ("KDnuggets", "https://www.kdnuggets.com", "data science e ML"),
    ("Towards Data Science", "https://towardsdatascience.com", "data science e ML"),
    ("Analytics Vidhya", "https://www.analyticsvidhya.com", "data science e ML"),
    ("Analytics India Magazine", "https://analyticsindiamag.com", "IA e analytics"),
    ("Let's Data Science (notícias)", "https://letsdatascience.com/news", "IA e dados"),
    ("Techstrong.ai", "https://techstrong.ai", "IA corporativa"),
    ("Slator", "https://slator.com", "IA de linguagem"),
]:
    add(n, "portal", "médio", t, "en", u)

# ---------- Varejo e comércio (médio) ----------
for n, u in [
    ("Retail Dive", "https://www.retaildive.com"), ("Chain Store Age", "https://chainstoreage.com"),
    ("Modern Retail", "https://www.modernretail.co"), ("CMSWire", "https://www.cmswire.com"),
    ("PaymentsJournal", "https://www.paymentsjournal.com"), ("Digital Commerce 360", "https://www.digitalcommerce360.com"),
    ("Retail TouchPoints", "https://www.retailtouchpoints.com"), ("PPC Land", "https://ppc.land"),
]:
    add(n, "portal", "médio", "varejo, e-commerce e IA", "en", u)

# ---------- Brasil ----------
for n, u, p, t in [
    ("Exame (Inteligência Artificial)", "https://exame.com/inteligencia-artificial/", "grande", "negócios e IA"),
    ("Valor Econômico (tecnologia)", "https://valor.globo.com/empresas/tech/", "grande", "negócios e tecnologia"),
    ("InfoMoney (tecnologia)", "https://www.infomoney.com.br/negocios/", "grande", "negócios e tecnologia"),
    ("Folha (tec)", "https://www1.folha.uol.com.br/tec/", "grande", "tecnologia"),
    ("Estadão Link", "https://www.estadao.com.br/link/", "grande", "tecnologia"),
    ("g1 Tecnologia", "https://g1.globo.com/tecnologia/", "grande", "tecnologia"),
    ("Olhar Digital", "https://olhardigital.com.br", "grande", "tecnologia"),
    ("Tecnoblog", "https://tecnoblog.net", "grande", "tecnologia"),
    ("Canaltech", "https://canaltech.com.br", "grande", "tecnologia"),
    ("Tecmundo", "https://www.tecmundo.com.br", "grande", "tecnologia"),
    ("NeoFeed", "https://neofeed.com.br", "médio", "negócios e inovação"),
    ("MIT Technology Review Brasil", "https://mittechreview.com.br", "médio", "tecnologia e IA"),
    ("IT Forum", "https://itforum.com.br", "médio", "TI corporativa"),
    ("TI Inside", "https://tiinside.com.br", "médio", "TI corporativa"),
    ("Baguete", "https://www.baguete.com.br", "médio", "TI corporativa"),
    ("Convergência Digital", "https://www.convergenciadigital.com.br", "médio", "TI e telecom"),
    ("Computerworld Brasil", "https://computerworld.com.br", "médio", "TI corporativa"),
    ("InfoQ Brasil", "https://www.infoq.com/br/", "médio", "arquitetura, dados e IA"),
    ("StartSe", "https://www.startse.com", "médio", "inovação e negócios"),
    ("Mercado & Consumo", "https://mercadoeconsumo.com.br", "médio", "varejo"),
    ("E-Commerce Brasil", "https://www.ecommercebrasil.com.br", "médio", "e-commerce"),
    ("Meio & Mensagem (Proxxima)", "https://www.meioemensagem.com.br/proxxima", "médio", "marketing e tecnologia"),
    ("Showmetech", "https://www.showmetech.com.br", "médio", "tecnologia"),
    ("Distrito (blog)", "https://www.distrito.me/blog", "nicho", "inovação e IA"),
    ("Data Hackers (newsletter)", "https://www.datahackers.news", "médio", "dados e IA"),
]:
    add(n, "portal", p, t, "pt", u)

# ---------- Newsletters ----------
for n, u, p, t, l in [
    ("Data Engineering Weekly", "https://www.dataengineeringweekly.com", "médio", "engenharia de dados", "en"),
    ("Analytics Engineering Roundup (dbt)", "https://roundup.getdbt.com", "médio", "analytics engineering", "en"),
    ("Seattle Data Guy", "https://seattledataguy.substack.com", "nicho", "engenharia de dados", "en"),
    ("Data Engineering Central", "https://dataengineeringcentral.substack.com", "nicho", "engenharia de dados", "en"),
    ("Joe Reis", "https://joereis.substack.com", "nicho", "engenharia de dados", "en"),
    ("benn.substack (Benn Stancil)", "https://benn.substack.com", "nicho", "analytics e mercado de dados", "en"),
    ("Start Data Engineering", "https://www.startdataengineering.com", "nicho", "engenharia de dados", "en"),
    ("Simon Späti (ssp.sh)", "https://www.ssp.sh", "nicho", "engenharia de dados", "en"),
    ("Apache Data Lakehouse Weekly (Alex Merced)", "https://amdatalakehouse.substack.com", "nicho", "Iceberg, Polaris, Arrow, Parquet", "en"),
    ("Data Elixir", "https://dataelixir.com", "nicho", "data science", "en"),
    ("Data Science Weekly", "https://www.datascienceweekly.org", "nicho", "data science", "en"),
    ("TLDR AI", "https://tldr.tech/ai", "grande", "IA", "en"),
    ("TLDR Data", "https://tldr.tech/data", "médio", "dados", "en"),
    ("The Rundown AI", "https://www.therundown.ai", "grande", "IA", "en"),
    ("The Neuron", "https://www.theneurondaily.com", "grande", "IA", "en"),
    ("Superhuman AI", "https://www.superhuman.ai", "grande", "IA", "en"),
    ("Ben's Bites", "https://www.bensbites.com", "médio", "IA", "en"),
    ("The Batch (DeepLearning.AI)", "https://www.deeplearning.ai/the-batch/", "grande", "IA", "en"),
    ("Import AI (Jack Clark)", "https://jack-clark.net", "médio", "pesquisa e política de IA", "en"),
    ("AlphaSignal", "https://alphasignal.ai", "médio", "pesquisa e modelos", "en"),
    ("TheSequence", "https://thesequence.substack.com", "médio", "pesquisa em IA", "en"),
    ("Last Week in AI", "https://lastweekin.ai", "médio", "IA", "en"),
    ("The Median (DataCamp)", "https://www.datacamp.com/newsletter", "médio", "dados e IA", "en"),
    ("One Useful Thing (Ethan Mollick)", "https://www.oneusefulthing.org", "médio", "IA no trabalho", "en"),
    ("Simon Willison", "https://simonwillison.net", "nicho", "LLMs e engenharia de IA", "en"),
    ("Interconnects (Nathan Lambert)", "https://www.interconnects.ai", "nicho", "modelos abertos e pós-treino", "en"),
    ("Ahead of AI (Sebastian Raschka)", "https://magazine.sebastianraschka.com", "nicho", "pesquisa em LLMs", "en"),
    ("Latent Space (newsletter e AINews)", "https://www.latent.space", "médio", "engenharia de IA", "en"),
    ("ChinAI", "https://chinai.substack.com", "nicho", "IA na China", "en"),
    ("Techpresso", "https://www.techpresso.co", "médio", "tecnologia e IA", "en"),
    ("AI Weekly (aiweekly.co)", "https://aiweekly.co", "nicho", "IA (alertas diários)", "en"),
    ("Business Conversations (Buttondown)", "https://buttondown.com/bizconvos", "nicho", "agentes de consumo", "en"),
    ("Next AI Model (Buttondown)", "https://buttondown.com/llmdrops", "nicho", "lançamentos de modelos", "en"),
    ("ThursdAI", "https://thursdai.news", "nicho", "lançamentos de IA", "en"),
    ("DuckDB Ecosystem Newsletter (MotherDuck)", "https://motherduck.com/blog/", "nicho", "DuckDB", "en"),
    ("Data Hackers News", "https://www.datahackers.news", "médio", "dados e IA", "pt"),
    ("The News (tech)", "https://thenewscc.com.br", "grande", "notícias gerais e tecnologia", "pt"),
]:
    add(n, "newsletter", p, t, l, u)

# ---------- Agregadores, rastreadores e comunidades ----------
for n, u, p, t in [
    ("Hacker News", "https://news.ycombinator.com", "grande", "comunidade de tecnologia"),
    ("Reddit r/dataengineering", "https://www.reddit.com/r/dataengineering/", "médio", "engenharia de dados"),
    ("Reddit r/MachineLearning", "https://www.reddit.com/r/MachineLearning/", "médio", "ML"),
    ("Reddit r/LocalLLaMA", "https://www.reddit.com/r/LocalLLaMA/", "médio", "modelos abertos"),
    ("Reddit r/datascience", "https://www.reddit.com/r/datascience/", "médio", "data science"),
    ("Reddit r/ClaudeAI", "https://www.reddit.com/r/ClaudeAI/", "médio", "Claude"),
    ("Digg AI", "https://digg.com/ai", "médio", "agregador de IA"),
    ("BizToc", "https://biztoc.com", "médio", "agregador de negócios"),
    ("The Outpost AI", "https://theoutpost.ai", "nicho", "agregador de IA"),
    ("releases.sh (dados)", "https://releases.sh/collections/data-engineering", "nicho", "lançamentos de ferramentas de dados"),
    ("Releasebot", "https://releasebot.io", "nicho", "notas de versão"),
    ("Capital & Compute", "https://capitalandcompute.net", "nicho", "preço e índice de modelos"),
    ("LLM Stats", "https://llm-stats.com", "nicho", "benchmarks de modelos"),
    ("Artificial Analysis", "https://artificialanalysis.ai", "médio", "índice de modelos"),
    ("Hugging Face (blog e trending)", "https://huggingface.co/blog", "médio", "modelos abertos"),
    ("arXiv (cs.LG, cs.DB)", "https://arxiv.org/list/cs.DB/recent", "médio", "artigos científicos"),
    ("GitHub Trending", "https://github.com/trending", "grande", "projetos open source"),
    ("FourWeekMBA", "https://fourweekmba.com", "nicho", "negócios e IA"),
    ("Dealroom (notícias)", "https://dealroom.co/news", "nicho", "startups e mercado"),
]:
    add(n, "agregador/comunidade", p, t, "en", u)

# ---------- Blogs oficiais de fornecedores ----------
for n, u in [
    ("Databricks Blog", "https://www.databricks.com/blog"), ("Databricks Release Notes", "https://docs.databricks.com/aws/en/release-notes/product/"),
    ("Snowflake Blog", "https://www.snowflake.com/en/blog/"), ("dbt Labs Blog", "https://www.getdbt.com/blog"),
    ("AWS Big Data Blog", "https://aws.amazon.com/blogs/big-data/"), ("AWS News Blog", "https://aws.amazon.com/blogs/aws/"),
    ("Google Cloud Blog (dados e IA)", "https://cloud.google.com/blog/products/data-analytics"),
    ("Microsoft Fabric Blog", "https://blog.fabric.microsoft.com"), ("DuckDB Blog", "https://duckdb.org/news/"),
    ("MotherDuck Blog", "https://motherduck.com/blog/"), ("ClickHouse Blog", "https://clickhouse.com/blog"),
    ("Confluent Blog", "https://www.confluent.io/blog/"), ("Dremio Blog", "https://www.dremio.com/blog/"),
    ("Fivetran Blog", "https://www.fivetran.com/blog"), ("Atlan (Know)", "https://atlan.com/know/"),
    ("Anthropic News", "https://www.anthropic.com/news"), ("OpenAI News", "https://openai.com/news/"),
    ("Google DeepMind Blog", "https://deepmind.google/discover/blog/"), ("Meta AI Blog", "https://ai.meta.com/blog/"),
    ("Mistral AI News", "https://mistral.ai/news/"), ("Apache Iceberg", "https://iceberg.apache.org"),
    ("Apache Spark News", "https://spark.apache.org/news/"),
]:
    add(n, "blog oficial", "médio", "fornecedor / projeto", "en", u, "fonte primária; não conta como repercussão")

# ---------- Podcasts ----------
for n, p, t, l in [
    ("Data Engineering Podcast (Tobias Macey)", "médio", "engenharia de dados", "en"),
    ("The Analytics Engineering Podcast (dbt)", "nicho", "analytics engineering", "en"),
    ("Monday Morning Data Chat", "nicho", "engenharia de dados", "en"),
    ("The Joe Reis Show", "nicho", "engenharia de dados", "en"),
    ("Data Brew (Databricks)", "nicho", "dados e IA", "en"),
    ("The Data Flowcast (Airflow)", "nicho", "orquestração", "en"),
    ("Analytics Power Hour", "nicho", "analytics", "en"),
    ("DataFramed (DataCamp)", "médio", "dados e IA", "en"),
    ("Data Skeptic", "médio", "data science", "en"),
    ("Super Data Science (Jon Krohn)", "médio", "data science e IA", "en"),
    ("Practical AI", "médio", "IA aplicada", "en"),
    ("The TWIML AI Podcast", "médio", "ML e IA", "en"),
    ("Latent Space: The AI Engineer Podcast", "médio", "engenharia de IA", "en"),
    ("The Cognitive Revolution", "médio", "IA", "en"),
    ("No Priors", "médio", "IA e startups", "en"),
    ("Dwarkesh Podcast", "médio", "pesquisa de fronteira", "en"),
    ("Hard Fork (NYT)", "grande", "tecnologia", "en"),
    ("The AI Daily Brief", "médio", "notícias de IA", "en"),
    ("Machine Learning Street Talk", "médio", "pesquisa em ML", "en"),
    ("How I AI", "nicho", "IA no trabalho", "en"),
    ("Lex Fridman Podcast", "grande", "tecnologia e ciência", "en"),
    ("Data Hackers Podcast", "médio", "dados e IA", "pt"),
    ("Hipsters Ponto Tech", "médio", "tecnologia", "pt"),
]:
    add(n, "podcast", p, t, l, YT(n), "também em Spotify e Apple Podcasts")

# ---------- Canais de YouTube ----------
for n, p, t, l in [
    ("Amazon Web Services", "grande", "keynotes e lançamentos", "en"),
    ("Databricks", "médio", "lançamentos e cases", "en"),
    ("Snowflake Inc.", "médio", "lançamentos e cases", "en"),
    ("Microsoft Fabric", "médio", "Fabric e Power BI", "en"),
    ("Google Cloud Tech", "grande", "nuvem e IA", "en"),
    ("AI Engineer (conferência)", "médio", "engenharia de IA", "en"),
    ("DeepLearningAI", "grande", "cursos de IA", "en"),
    ("Seattle Data Guy", "médio", "engenharia de dados", "en"),
    ("Data with Zach", "médio", "engenharia de dados", "en"),
    ("Andreas Kretz Learn Data Engineering", "nicho", "engenharia de dados", "en"),
    ("Alex The Analyst", "grande", "analytics", "en"),
    ("Luke Barousse", "médio", "analytics", "en"),
    ("StatQuest with Josh Starmer", "grande", "estatística e ML", "en"),
    ("3Blue1Brown", "grande", "matemática e redes neurais", "en"),
    ("Two Minute Papers", "grande", "pesquisa em IA", "en"),
    ("Yannic Kilcher", "médio", "artigos de ML", "en"),
    ("AI Explained", "médio", "notícias de IA", "en"),
    ("Matthew Berman", "grande", "notícias e testes de IA", "en"),
    ("Fireship", "grande", "desenvolvimento", "en"),
    ("Andrej Karpathy", "grande", "LLMs", "en"),
    ("Sam Witteveen", "nicho", "agentes e LLMs", "en"),
    ("Krish Naik", "grande", "data science", "en"),
    ("codebasics", "grande", "data science", "en"),
    ("sentdex", "grande", "Python e ML", "en"),
    ("freeCodeCamp.org", "grande", "programação e dados", "en"),
    ("Ken Jee", "médio", "carreira em dados", "en"),
    ("NBC News (tecnologia)", "grande", "notícias", "en"),
    ("CNBC Television", "grande", "negócios", "en"),
    ("Data Hackers", "médio", "dados e IA", "pt"),
    ("Téo Me Why", "nicho", "dados e IA", "pt"),
    ("Programação Dinâmica", "médio", "IA e programação", "pt"),
    ("Código Fonte TV", "grande", "tecnologia", "pt"),
    ("Filipe Deschamps", "grande", "notícias de tecnologia", "pt"),
    ("Fabio Akita", "grande", "tecnologia", "pt"),
    ("Mario Filho", "nicho", "machine learning", "pt"),
    ("Sandeco", "médio", "IA", "pt"),
    ("Hashtag Treinamentos", "grande", "dados e Excel", "pt"),
]:
    add(n, "canal YouTube", p, t, l, YT(n))

# ---------- Tags e hashtags de vídeo (YouTube, Shorts e outras plataformas) ----------
for tag, t in [
    ("dataengineering", "engenharia de dados"), ("engenhariadedados", "engenharia de dados"),
    ("databricks", "Databricks"), ("snowflake", "Snowflake"), ("dbt", "dbt"), ("duckdb", "DuckDB"),
    ("apacheiceberg", "Iceberg"), ("lakehouse", "lakehouse"), ("dataanalytics", "analytics"),
    ("powerbi", "Power BI"), ("sql", "SQL"), ("datascience", "data science"), ("cienciadedados", "data science"),
    ("machinelearning", "ML"), ("mlops", "MLOps"), ("timeseries", "séries temporais"), ("forecasting", "previsão"),
    ("llm", "LLMs"), ("genai", "IA generativa"), ("aiagents", "agentes"), ("agenticai", "agentes"),
    ("agenticcommerce", "comércio com agentes"), ("mcp", "Model Context Protocol"), ("semanticlayer", "camada semântica"),
    ("rag", "RAG"), ("claudecode", "agentes de código"), ("inteligenciaartificial", "IA"), ("awsreinvent", "AWS re:Invent"),
    ("ainews", "notícias de IA"), ("blackfriday", "varejo"),
]:
    add("#" + tag, "tag de vídeo", "—", t, "pt" if tag in ("engenhariadedados", "cienciadedados", "inteligenciaartificial") else "en", TAG(tag),
        "usar também no TikTok, Instagram e LinkedIn")

out = sys.argv[1]
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["nome", "tipo", "porte", "tema", "idioma", "url", "nota"])
    w.writerows(S)
print(len(S), "fontes")
