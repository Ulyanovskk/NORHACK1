# NORHACK - Offensive AI Assistant

NORHACK est un outil d'assistance pour pentesters professionnels et bug bounty hunters, conçu pour fonctionner sur WSL2. Il automatise l'analyse des résultats d'outils de sécurité standards en utilisant la puissance de Claude Haiku et DeepSeek V3.

## 🚀 Caractéristiques

- **Multi-LLM Routing** : Claude Haiku pour l'analyse stratégique et DeepSeek V3 pour la génération de payloads.
- **Modes Flexibles** : 
  - **Wrapper** : `hack nmap -sV cible.com`
  - **Pipe** : `nmap -sV cible.com | hack`
- **Session Intelligente** : Mémorise le contexte (ports, services, cibles) pour des recommandations plus précises.
- **Rendu Rich** : Interface terminal élégante avec tableaux, couleurs et indicateurs de progression.
- **Parsers Dédiés** : Support de `nmap`, `gobuster`, `sqlmap`, `nikto`, `ffuf`, `nuclei`.

## 🛠 Installation (WSL2)

```bash
chmod +x install.sh
./install.sh
source ~/.bashrc # ou ~/.zshrc
```

## 🔑 Configuration

Éditez le fichier `.env` et ajoutez vos clés API :
- `ANTHROPIC_API_KEY`
- `DEEPSEEK_API_KEY`

## 📂 Structure

- `core/` : Logique centrale (session, routing, analyzer).
- `llm/` : Clients API et prompts spécialisés.
- `parsers/` : Logique de parsing pour chaque outil.
- `tools/` : Utilitaires externes (CVE lookup).

## ⚖️ Avertissement Légal

Cet outil est destiné exclusivement à un usage professionnel et éthique dans le cadre de tests d'intrusion autorisés. L'utilisateur est responsable de ses actions.
