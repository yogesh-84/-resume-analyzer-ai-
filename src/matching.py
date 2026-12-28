"""Transparent, deterministic keyword matching; no hiring decisions."""
from dataclasses import dataclass
import re
from .extraction import clean_text

SKILLS = {
    "Python": ["python"], "JavaScript": ["javascript", "js", "ecmascript"], "TypeScript": ["typescript"],
    "Java": ["java"], "C": ["c programming", "c language"], "C++": ["c++", "cpp"], "C#": ["c#", "c sharp"],
    "Go": ["golang", "go programming"], "Rust": ["rust"], "PHP": ["php"], "Ruby": ["ruby"],
    "HTML": ["html", "html5"], "CSS": ["css", "css3"], "React": ["react", "react.js", "reactjs"],
    "Vue": ["vue", "vue.js"], "Angular": ["angular"], "Node.js": ["node.js", "nodejs", "node js"],
    "Express": ["express.js", "expressjs", "express framework"], "FastAPI": ["fastapi"],
    "Flask": ["flask"], "Django": ["django"], "Streamlit": ["streamlit"], "REST APIs": ["rest api", "restful", "rest apis"],
    "SQL": ["sql"], "PostgreSQL": ["postgresql", "postgres"], "MySQL": ["mysql"], "SQLite": ["sqlite"],
    "MongoDB": ["mongodb", "mongo db"], "Redis": ["redis"], "Git": ["git"], "GitHub": ["github"],
    "Linux": ["linux", "ubuntu", "debian"], "Bash": ["bash", "shell scripting"], "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"], "CI/CD": ["ci/cd", "continuous integration", "continuous delivery"],
    "AWS": ["aws", "amazon web services"], "Azure": ["azure"], "GCP": ["gcp", "google cloud"],
    "Terraform": ["terraform"], "Ansible": ["ansible"], "OpenTelemetry": ["opentelemetry", "otel"],
    "Prometheus": ["prometheus"], "Grafana": ["grafana"], "RabbitMQ": ["rabbitmq"], "Kafka": ["kafka"],
    "Machine learning": ["machine learning"], "Deep learning": ["deep learning"], "Pandas": ["pandas"],
    "NumPy": ["numpy"], "Scikit-learn": ["scikit-learn", "sklearn"], "PyTorch": ["pytorch"],
    "TensorFlow": ["tensorflow"], "NLP": ["nlp", "natural language processing"], "RAG": ["rag", "retrieval augmented generation", "retrieval-augmented generation"],
    "LLMs": ["llm", "llms", "large language model", "large language models"], "LlamaIndex": ["llamaindex"],
    "LangChain": ["langchain"], "OpenAI": ["openai"], "Cybersecurity": ["cybersecurity", "cyber security"],
    "Networking": ["networking", "tcp/ip"], "OWASP": ["owasp"], "SIEM": ["siem"],
    "Security testing": ["security testing", "vulnerability assessment"], "System calls": ["system calls", "syscall", "syscalls"],
    "Unit testing": ["unit testing", "unit tests", "pytest", "unittest"], "API testing": ["api testing", "postman"],
    "Excel": ["excel"], "Power BI": ["power bi"], "Tableau": ["tableau"], "Communication": ["communication"],
    "Project management": ["project management"], "Technical writing": ["technical writing"], "Agile": ["agile", "scrum"],
}

@dataclass(frozen=True)
class MatchResult:
    required: tuple[str, ...]
    matched: tuple[str, ...]
    missing: tuple[str, ...]
    additional: tuple[str, ...]

    @property
    def coverage(self) -> int | None:
        return round(100 * len(self.matched) / len(self.required)) if self.required else None

def extract_skills(text: str) -> set[str]:
    normalized = " ".join(text.casefold().split())
    found = set()
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            if re.search(r"(?<![\w])" + re.escape(alias.casefold()) + r"(?![\w])", normalized):
                found.add(skill)
                break
    return found

def compare(resume: str, job: str) -> MatchResult:
    resume_skills = extract_skills(clean_text(resume, "resume text"))
    job_skills = extract_skills(clean_text(job, "job description"))
    return MatchResult(tuple(sorted(job_skills)), tuple(sorted(resume_skills & job_skills)),
                       tuple(sorted(job_skills - resume_skills)), tuple(sorted(resume_skills - job_skills)))
