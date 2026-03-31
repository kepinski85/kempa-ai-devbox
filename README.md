# Kempa AI DevBox

Kempa AI DevBox is a Raspberry Pi 4 based multi-agent AI environment for learning programming and building projects step by step.

The idea is simple: instead of using AI only as a chatbot, this project turns it into a small teaching and building team running on my own setup.

---

## Goals

- learn programming through guided collaboration  
- build small real projects with AI support  
- run a lightweight multi-agent workflow on Raspberry Pi  
- keep the setup portable, reproducible, and extendable  

---

## Current Setup

- Raspberry Pi 4  
- external HDD mounted as project storage  
- Raspberry Pi OS Lite  
- Docker / Docker Compose  
- Python 3.11  
- CrewAI  
- OpenAI API  

---

## Agent Roles

### Mentor
Explains concepts, adjusts to the user level, and gives small practical tasks.

### Builder
Helps build code step by step without taking over the whole process.

### Reviewer
Reviews code, explains mistakes, and suggests improvements.

---

## Project Structure

```
kempa-ai-devbox/
├── agents/
│   ├── mentor.py
│   ├── builder.py
│   └── reviewer.py
├── core/
│   └── orchestrator.py
├── memory/
│   ├── session.json
│   └── user.json
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── main.py
├── requirements.txt
└── README.md
```

---

## How It Works

1. The user describes what they want to learn or build  
2. The Mentor explains the next logical step  
3. The Builder suggests implementation steps and partial code  
4. The Reviewer checks code and gives feedback  
5. (Planned) Session progress is saved into memory  

---

## Run

```bash
docker compose up -d --build
docker exec -it kempa-ai python /app/main.py
```

---

## Roadmap

- [x] Raspberry Pi + Docker setup  
- [x] First working agent  
- [x] Multi-agent learning flow  
- [ ] Session memory  
- [ ] Review user-submitted code  
- [ ] Better CLI interface  
- [ ] Mini learning projects  
- [ ] GitHub progress tracking  

---

## Why This Project Exists

I wanted something more than "AI answers questions".

The goal is to build a personal AI lab that teaches me, collaborates with me, and grows into a real long-term project.

---

## Disclaimer

This project uses external API access and requires your own `.env` file with API credentials.

Never commit secrets to the repository.