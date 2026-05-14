import json
import os

god_tier_db = {
  "frontend developer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["JavaScript (ES6+) Mastery", "React Core (Hooks & Context)", "Vite, Git & GitHub Workflows"],
        "daily_ritual": "60 mins coding: Focus on vanilla JS, DOM manipulation, and building simple UI components.",
        "hero_project": "Dynamic Portfolio Website",
        "hero_project_desc": "A fast, responsive Vite+React portfolio scoring 95+ on Lighthouse, deployed on Vercel.",
        "milestone": "Build & deploy 3 functional web apps without tutorials.",
        "salary_unlock": "₹4-6 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["State Management (Redux Toolkit)", "API Integration (REST/GraphQL)", "Advanced CSS (Tailwind/Framer Motion)"],
        "daily_ritual": "90 mins: Solve 1 DOM-based LeetCode problem, build 1 complex React component.",
        "hero_project": "E-Commerce Storefront",
        "hero_project_desc": "Full shopping cart flow, payment gateway mock integration, and secure user authentication.",
        "milestone": "Clear 2 technical mock interviews flawlessly.",
        "salary_unlock": "₹8-12 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Next.js & Server-Side Rendering", "Frontend System Design", "CI/CD & Web Performance"],
        "daily_ritual": "120 mins: Study React internals, contribute to open-source UI libraries.",
        "hero_project": "High-Performance SaaS Dashboard",
        "hero_project_desc": "Complex data visualization, real-time WebSockets, micro-frontends architecture.",
        "milestone": "Lead a frontend architecture design session.",
        "salary_unlock": "₹15-30+ LPA"
      }
    },
    "candidate_story": "I am a performance-obsessed Frontend Engineer with a proven track record of shipping fast, responsive web applications. I architected a highly scalable e-commerce storefront using React and Redux that perfectly balances complex state management with a flawless user experience. I am ready to drive UI excellence at [Company Name]."
  },

  "backend developer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Node.js / Python Basics", "RESTful API Design", "SQL (PostgreSQL/MySQL) & DBMS"],
        "daily_ritual": "60 mins: Write raw SQL queries and build 1 new CRUD endpoint.",
        "hero_project": "Secure Task API",
        "hero_project_desc": "A high-speed CRUD API with JWT authentication, role-based access, and input validation.",
        "milestone": "Deploy a functional API to Render/Railway.",
        "salary_unlock": "₹4-6 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Caching (Redis)", "Docker & Containerization", "ORM / Query Optimization"],
        "daily_ritual": "90 mins: 1 LeetCode Medium (HashMaps/Trees), optimize slow database queries.",
        "hero_project": "Social Media Notification Engine",
        "hero_project_desc": "A backend service handling thousands of concurrent requests using Redis and WebSockets.",
        "milestone": "Achieve 90% test coverage and sub-100ms API response times.",
        "salary_unlock": "₹8-15 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["System Design & Scalability", "Microservices (Kafka/RabbitMQ)", "Kubernetes Deployments"],
        "daily_ritual": "120 mins: Architect distributed systems, read engineering blogs (Netflix/Uber).",
        "hero_project": "Distributed Payment Gateway",
        "hero_project_desc": "A fault-tolerant payment processor simulating high-concurrency transactions and message queues.",
        "milestone": "Design an architecture capable of 10,000 requests per second.",
        "salary_unlock": "₹18-35+ LPA"
      }
    },
    "candidate_story": "I am a backend specialist who builds resilient, high-speed architectures. I engineered a scalable notification engine utilizing Redis caching and Docker containerization, cutting API response times by 40%. My focus is on writing bulletproof code and scalable system design for mission-critical applications."
  },

  "full stack developer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["MERN/PERN Stack Basics", "Building REST APIs", "Connecting React to Node.js"],
        "daily_ritual": "90 mins: Build 1 UI component, wire it to a custom database endpoint.",
        "hero_project": "Full-Stack Blog Engine",
        "hero_project_desc": "A complete CRUD application with user auth, rich text editing, and MongoDB integration.",
        "milestone": "Deploy both frontend (Vercel) and backend (Railway) successfully.",
        "salary_unlock": "₹5-8 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["State Management", "Authentication (OAuth/JWT)", "Database Indexing & Queries"],
        "daily_ritual": "90 mins: 1 LeetCode problem, refactor messy code for better performance.",
        "hero_project": "E-Commerce Platform",
        "hero_project_desc": "End-to-end shopping cart, Stripe integration, admin dashboard, and scalable PostgreSQL database.",
        "milestone": "Clear full-stack system design and coding mock interviews.",
        "salary_unlock": "₹10-18 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Micro-Frontends & Microservices", "AWS/Cloud Deployment", "CI/CD Pipelines"],
        "daily_ritual": "120 mins: Architect cloud-native solutions, study scalable database sharding.",
        "hero_project": "Multi-Tenant SaaS Application",
        "hero_project_desc": "A cloud-hosted SaaS with role-based access, subscription billing, and automated CI/CD deployment.",
        "milestone": "Design and deploy a highly available cloud architecture.",
        "salary_unlock": "₹20-40+ LPA"
      }
    },
    "candidate_story": "I am a product-minded Full Stack Engineer capable of owning entire application lifecycles from database architecture to responsive UI. I built and deployed a comprehensive e-commerce platform handling end-to-end user flows and secure payments. I thrive in cross-functional teams bridging the gap between seamless user experiences and robust backend logic."
  },

  "data scientist": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Python & Pandas Mastery", "SQL Querying & Joins", "Statistics & Probability"],
        "daily_ritual": "90 mins: Clean noisy datasets using Pandas, solve 2 complex SQL queries.",
        "hero_project": "Exploratory Market Analysis",
        "hero_project_desc": "Deep dive into a Kaggle dataset to extract actionable business insights with visual dashboards.",
        "milestone": "Present a comprehensive data story answering 3 business questions.",
        "salary_unlock": "₹6-10 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Machine Learning (Scikit-Learn)", "A/B Testing", "Data Visualization (Tableau/PowerBI)"],
        "daily_ritual": "90 mins: Train regression/classification models, tune hyperparameters.",
        "hero_project": "Customer Churn Predictor",
        "hero_project_desc": "An end-to-end ML pipeline that predicts user churn with 85%+ accuracy, deployed via Streamlit.",
        "milestone": "Deploy 1 fully functioning Machine Learning model to production.",
        "salary_unlock": "₹12-20 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Deep Learning (PyTorch)", "MLOps & Model Monitoring", "Big Data (Spark/PySpark)"],
        "daily_ritual": "120 mins: Read ML research papers, optimize model inference speeds.",
        "hero_project": "Real-Time Recommendation Engine",
        "hero_project_desc": "A scalable deep-learning model using collaborative filtering on big data clusters.",
        "milestone": "Architect an automated MLOps pipeline for continuous training.",
        "salary_unlock": "₹25-45+ LPA"
      }
    },
    "candidate_story": "I am a Data Scientist who transforms raw data into high-impact business strategies. I engineered a machine learning pipeline that accurately predicts customer churn, deploying the model into a live dashboard for stakeholders. I bridge the gap between advanced statistical modeling and actionable, revenue-driving business insights."
  },

  "devops engineer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Linux Administration", "Git & Version Control", "Shell/Python Scripting"],
        "daily_ritual": "60 mins: Live exclusively in the Linux terminal, automate 1 manual task with Bash.",
        "hero_project": "Automated Server Provisioner",
        "hero_project_desc": "A collection of bash and python scripts that fully configures a bare-metal Linux server securely.",
        "milestone": "Automate a complete application setup without human intervention.",
        "salary_unlock": "₹6-9 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Docker Containerization", "CI/CD Pipelines (Jenkins/GitHub Actions)", "Cloud Basics (AWS)"],
        "daily_ritual": "90 mins: Dockerize open-source apps, fix broken CI/CD builds.",
        "hero_project": "Zero-Downtime Deployment Pipeline",
        "hero_project_desc": "A robust GitHub Actions pipeline that builds, tests, and deploys a Node.js app to AWS EC2 seamlessly.",
        "milestone": "Achieve a 5-minute code-to-production deployment time.",
        "salary_unlock": "₹12-22 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Kubernetes Orchestration", "Infrastructure as Code (Terraform)", "Monitoring (Prometheus/Grafana)"],
        "daily_ritual": "120 mins: Design auto-scaling cloud architectures, study site reliability engineering (SRE).",
        "hero_project": "Cloud-Native K8s Infrastructure",
        "hero_project_desc": "A production-grade Kubernetes cluster deployed via Terraform with full Prometheus monitoring.",
        "milestone": "Architect a highly available infrastructure that survives node failures.",
        "salary_unlock": "₹25-45+ LPA"
      }
    },
    "candidate_story": "I am a DevOps Engineer obsessed with automation and infrastructure reliability. I built a zero-downtime CI/CD deployment pipeline and containerized legacy applications, accelerating deployment velocity by 50%. I focus on building resilient, scalable cloud architectures using modern Infrastructure-as-Code principles."
  },
  
  "software engineer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Data Structures & Algorithms", "Core Language (Java/Python/C++)", "Object-Oriented Programming"],
        "daily_ritual": "90 mins: Solve 2 LeetCode problems (Array/Strings), build 1 CLI application.",
        "hero_project": "Algorithmic Trading Bot (Simulated)",
        "hero_project_desc": "A high-performance command-line tool that ingests historical data and calculates moving averages.",
        "milestone": "Consistently solve LeetCode Medium problems in under 25 minutes.",
        "salary_unlock": "₹5-10 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["System Design Basics", "Databases & SQL", "REST API Development"],
        "daily_ritual": "90 mins: 1 LeetCode Hard, study highly scalable database indexing.",
        "hero_project": "Url Shortener Service",
        "hero_project_desc": "A highly concurrent distributed URL shortener addressing race conditions and caching.",
        "milestone": "Clear 3 rigorous technical mock interviews with FAANG-style focus.",
        "salary_unlock": "₹12-25 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Distributed Systems", "Concurrency & Multi-threading", "Cloud Architecture"],
        "daily_ritual": "120 mins: Architect complex systems on a whiteboard, study DDIA (Designing Data-Intensive Applications).",
        "hero_project": "Distributed Key-Value Store",
        "hero_project_desc": "A custom fault-tolerant key-value store implementing consensus algorithms like Raft.",
        "milestone": "Lead a complex system design interview flawlessly.",
        "salary_unlock": "₹30-50+ LPA"
      }
    },
    "candidate_story": "I am a rigorous Software Engineer with deep expertise in algorithms, data structures, and scalable architectures. I engineered a highly concurrent URL shortening service handling thousands of requests per second through optimized database queries and caching. My strength lies in solving extremely complex algorithmic challenges and writing highly optimized production code."
  },

  "data engineer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Advanced SQL", "Python Scripting", "Data Modeling"],
        "daily_ritual": "60 mins: Write complex SQL window functions, build Python web scrapers.",
        "hero_project": "Automated ETL Pipeline",
        "hero_project_desc": "A Python script that extracts public API data, transforms it, and loads it into a localized PostgreSQL database.",
        "milestone": "Successfully process 1 million rows of data locally.",
        "salary_unlock": "₹6-9 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Cloud Data Warehouses (Snowflake/BigQuery)", "Apache Spark", "Airflow Orchestration"],
        "daily_ritual": "90 mins: Optimize sluggish Spark jobs, configure Airflow DAGs.",
        "hero_project": "Cloud Data Lake Architecture",
        "hero_project_desc": "An enterprise-grade pipeline using Airflow to move big data into Snowflake for analytics.",
        "milestone": "Deploy a scheduled, automated data pipeline to AWS/GCP.",
        "salary_unlock": "₹12-22 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Real-time Streaming (Kafka)", "Distributed Computing", "Data Governance"],
        "daily_ritual": "120 mins: Architect real-time streaming topologies, read engineering papers.",
        "hero_project": "Real-time Fraud Detection Pipeline",
        "hero_project_desc": "A Kafka and Spark Streaming architecture processing thousands of events per second with sub-second latency.",
        "milestone": "Architect a fault-tolerant streaming data architecture.",
        "salary_unlock": "₹28-45+ LPA"
      }
    },
    "candidate_story": "I am a Data Engineer specializing in building robust, high-volume ETL pipelines and scalable architectures. I orchestrated an enterprise-grade cloud data warehouse integration using Apache Airflow and Snowflake, eliminating data bottlenecks. I ensure data reliability and speed for mission-critical business intelligence operations."
  },

  "ai/ml engineer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Python & NumPy", "Linear Algebra & Calculus", "Machine Learning Algorithms"],
        "daily_ritual": "90 mins: Implement ML algorithms (Linear Regression, SVM) from scratch without libraries.",
        "hero_project": "Predictive Diagnostic AI",
        "hero_project_desc": "A Scikit-Learn model that classifies medical diagnoses from CSV data with high precision and recall.",
        "milestone": "Achieve 90%+ accuracy on three benchmark Kaggle datasets.",
        "salary_unlock": "₹8-12 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Deep Learning (PyTorch/TensorFlow)", "Computer Vision / NLP", "Model API Deployment"],
        "daily_ritual": "120 mins: Train neural networks on GPUs, optimize model inference times.",
        "hero_project": "Real-Time Object Detection API",
        "hero_project_desc": "A fine-tuned CNN deployed via FastAPI that identifies objects in live video streams.",
        "milestone": "Deploy a deep learning REST API capable of concurrent inferences.",
        "salary_unlock": "₹15-28 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Large Language Models (LLMs)", "Generative AI", "MLOps & Scalability"],
        "daily_ritual": "120 mins: Fine-tune Transformer models, build RAG pipelines.",
        "hero_project": "Enterprise RAG Architecture",
        "hero_project_desc": "A production-ready Retrieval-Augmented Generation system wrapping Llama 3 with customized enterprise data.",
        "milestone": "Architect a scalable, cost-efficient GenAI application.",
        "salary_unlock": "₹30-60+ LPA"
      }
    },
    "candidate_story": "I am an AI/ML Engineer who productionizes cutting-edge machine learning research. I engineered a highly accurate real-time computer vision API using PyTorch and FastAPI, enabling instantaneous object detection in video streams. I thrive at the intersection of deep mathematical modeling and highly scalable software engineering."
  },

  "mobile developer": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Dart & Flutter OR React Native", "Mobile UI/UX Principles", "State Management (Provider/Redux)"],
        "daily_ritual": "90 mins: Replicate beautiful Dribbble UI designs in code, practice state updates.",
        "hero_project": "Functional Social Clone",
        "hero_project_desc": "A pixel-perfect mobile app clone with live feeds, user profiles, and responsive layouts.",
        "milestone": "Publish 2 functioning apps to Expo / TestFlight.",
        "salary_unlock": "₹5-8 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["REST APIs & GraphQL", "Local Storage (SQLite/Realm)", "Device Hardware (Camera/GPS)"],
        "daily_ritual": "90 mins: Optimize app render cycles, implement complex API pagination.",
        "hero_project": "E-Commerce App with Payment",
        "hero_project_desc": "A full cross-platform app featuring cart logic, Stripe payments, and offline caching.",
        "milestone": "Successfully publish a production app to the Google Play Store or App Store.",
        "salary_unlock": "₹10-18 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Native Modules (Kotlin/Swift)", "CI/CD for Mobile", "Performance Profiling"],
        "daily_ritual": "120 mins: Write native bridge code, optimize app startup times and memory leaks.",
        "hero_project": "High-Performance Streaming App",
        "hero_project_desc": "A complex media streaming app featuring background processes, flawless memory management, and CI/CD deployment.",
        "milestone": "Lead the mobile architecture for a large-scale consumer application.",
        "salary_unlock": "₹22-40+ LPA"
      }
    },
    "candidate_story": "I am a Mobile Engineer dedicated to crafting flawless, high-performance cross-platform applications. I developed and launched a comprehensive e-commerce app featuring complex state management and seamless payment integrations. I specialize in bridging the gap between pixel-perfect UI designs and robust, offline-capable mobile architectures."
  },

  "cybersecurity analyst": {
    "career_roadmap": {
      "phase_1": {
        "label": "Foundation Sprint",
        "focus_areas": ["Networking (TCP/IP, DNS)", "Linux/Windows Internals", "Basic Scripting (Python/Bash)"],
        "daily_ritual": "90 mins: Analyze packet captures with Wireshark, trace network routes.",
        "hero_project": "Custom Network Scanner",
        "hero_project_desc": "A Python-based tool that scans IP ranges for open ports, vulnerabilities, and misconfigurations.",
        "milestone": "Achieve CompTIA Security+ or equivalent foundational certification.",
        "salary_unlock": "₹5-8 LPA"
      },
      "phase_2": {
        "label": "Job-Ready Sprint",
        "focus_areas": ["Ethical Hacking (Kali Linux)", "Web App Security (OWASP Top 10)", "Incident Response"],
        "daily_ritual": "90 mins: Complete HackTheBox or TryHackMe rooms, write security exploitation reports.",
        "hero_project": "Automated Web Vulnerability Tester",
        "hero_project_desc": "A script that autonomously detects SQL injection and XSS flaws in target web applications.",
        "milestone": "Clear OSCP or eJPT certifications, identify real vulnerabilities.",
        "salary_unlock": "₹10-18 LPA"
      },
      "phase_3": {
        "label": "Senior Engineer Path",
        "focus_areas": ["Cloud Security (AWS/Azure)", "Advanced Threat Hunting", "Reverse Engineering/Malware Analysis"],
        "daily_ritual": "120 mins: Architect zero-trust environments, analyze advanced persistent threats (APTs).",
        "hero_project": "Enterprise SIEM Integration",
        "hero_project_desc": "Architecting a secure logging and monitoring infrastructure using Splunk or ELK stack for rapid threat detection.",
        "milestone": "Lead a Red Team engagement or architect cloud-native security postures.",
        "salary_unlock": "₹25-45+ LPA"
      }
    },
    "candidate_story": "I am a Cybersecurity Analyst who proactively defends digital infrastructure against sophisticated threats. I engineered a custom network vulnerability scanner and mastered the OWASP Top 10 to secure web architectures before deployment. My focus is on aggressive threat hunting, robust incident response, and enforcing zero-trust security postures."
  }
}

os.makedirs("core/growth/assets", exist_ok=True)
with open("core/growth/assets/god_tier_roadmaps.json", "w", encoding="utf-8") as f:
    json.dump(god_tier_db, f, indent=2)

print("God-Tier Roadmaps DB generated successfully!")
