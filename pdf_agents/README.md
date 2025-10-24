# PDF AI Agents System

Un système multi-agents IA pour lire, analyser et résumer des fichiers PDF.

## Description

Ce système utilise une architecture multi-agents pour traiter des documents PDF de manière complète et efficace. Chaque agent a une responsabilité spécifique :

### Agents Disponibles

1. **PDFReaderAgent** 🔍
   - Extraction de texte depuis les fichiers PDF
   - Extraction des métadonnées (titre, auteur, etc.)
   - Lecture page par page
   - Recherche de texte dans le document

2. **PDFAnalyzerAgent** 📊
   - Analyse de la structure du contenu
   - Extraction de mots-clés
   - Détection de sections
   - Extraction d'URLs et emails
   - Analyse statistique du contenu

3. **PDFSummarizerAgent** 📝
   - Création de résumés automatiques
   - Extraction de phrases clés
   - Identification des sujets principaux
   - Extraction d'informations structurées (dates, noms, organisations)

4. **PDFOrchestratorAgent** 🎭
   - Coordonne tous les agents
   - Gère le workflow de traitement
   - Génère des rapports complets
   - Traite des lots de fichiers

## Installation

### Prérequis

```bash
pip install PyPDF2
```

### Structure du Projet

```
pdf_agents/
├── __init__.py                 # Package initialization
├── pdf_reader_agent.py         # Agent de lecture PDF
├── pdf_analyzer_agent.py       # Agent d'analyse
├── pdf_summarizer_agent.py     # Agent de résumé
├── pdf_orchestrator_agent.py   # Agent orchestrateur
└── README.md                   # Cette documentation
```

## Utilisation

### Exemple Simple

```python
from pdf_agents import PDFOrchestratorAgent

# Créer l'orchestrateur
orchestrator = PDFOrchestratorAgent()

# Traiter un PDF
result = orchestrator.process_pdf("mon_document.pdf")

# Générer un rapport
report = orchestrator.generate_report(result)
print(report)
```

### Traiter un Répertoire

```python
from pdf_agents import PDFOrchestratorAgent

orchestrator = PDFOrchestratorAgent()

# Traiter tous les PDFs dans un répertoire
results = orchestrator.process_directory(
    "./mes_pdfs",
    recursive=True,  # Inclure les sous-répertoires
    analyze=True,
    summarize=True
)

# Afficher les résultats
for result in results:
    if result.success:
        print(f"✓ {result.file_path}")
        print(f"  Pages: {result.content.num_pages}")
        print(f"  Mots: {result.analysis.word_count}")
```

### Recherche dans Plusieurs PDFs

```python
from pdf_agents import PDFOrchestratorAgent

orchestrator = PDFOrchestratorAgent()

# Rechercher un terme dans plusieurs PDFs
pdf_files = ["doc1.pdf", "doc2.pdf", "doc3.pdf"]
results = orchestrator.search_across_pdfs(
    query="intelligence artificielle",
    pdf_paths=pdf_files
)

# Afficher les résultats
for file_path, matches in results.items():
    print(f"\n{file_path}: {len(matches)} correspondances")
    for match in matches:
        print(f"  Page {match['page_num']}: {match['context']}")
```

### Utilisation des Agents Individuels

```python
from pdf_agents import PDFReaderAgent, PDFAnalyzerAgent, PDFSummarizerAgent

# Lire un PDF
reader = PDFReaderAgent()
content = reader.read_pdf("document.pdf")

# Analyser le contenu
analyzer = PDFAnalyzerAgent()
analysis = analyzer.analyze(content)
print(f"Mots-clés principaux: {analysis.top_keywords[:10]}")

# Créer un résumé
summarizer = PDFSummarizerAgent()
summary = summarizer.summarize(content, num_sentences=5)
print(f"Résumé: {summary.abstract}")
```

### Exporter les Résultats

```python
from pdf_agents import PDFOrchestratorAgent

orchestrator = PDFOrchestratorAgent()
result = orchestrator.process_pdf("document.pdf")

# Exporter en JSON
orchestrator.export_to_json(result, "resultat.json")

# Sauvegarder le rapport en texte
orchestrator.generate_report(result, output_path="rapport.txt")
```

## Fonctionnalités Détaillées

### PDFReaderAgent

- ✓ Lecture de fichiers PDF
- ✓ Extraction de texte page par page
- ✓ Extraction de métadonnées
- ✓ Recherche de texte
- ✓ Support des PDFs multi-pages

### PDFAnalyzerAgent

- ✓ Comptage de mots et analyse statistique
- ✓ Extraction de mots-clés (top N)
- ✓ Détection de sections et titres
- ✓ Extraction d'URLs
- ✓ Extraction d'adresses email
- ✓ Analyse de nombres
- ✓ Indicateurs linguistiques

### PDFSummarizerAgent

- ✓ Résumé extractif automatique
- ✓ Extraction de phrases clés
- ✓ Identification des sujets principaux
- ✓ Création d'abstract
- ✓ Résumés page par page
- ✓ Extraction de dates
- ✓ Extraction de noms
- ✓ Extraction d'organisations
- ✓ Extraction de termes techniques

### PDFOrchestratorAgent

- ✓ Orchestration de tous les agents
- ✓ Traitement de fichiers individuels
- ✓ Traitement par lots
- ✓ Traitement de répertoires (récursif)
- ✓ Recherche multi-documents
- ✓ Génération de rapports
- ✓ Export JSON
- ✓ Statut des agents

## Exemples d'Utilisation

Un script d'exemples complet est disponible : `example_pdf_usage.py`

Exécutez-le avec :

```bash
python example_pdf_usage.py
```

Le script contient 5 exemples détaillés :
1. Traitement d'un fichier PDF unique
2. Traitement de tous les PDFs d'un répertoire
3. Recherche dans plusieurs PDFs
4. Extraction d'informations spécifiques
5. Workflow personnalisé avec des agents individuels

## Architecture

Le système utilise une architecture orientée agents :

```
┌─────────────────────────┐
│  PDFOrchestratorAgent   │
│   (Coordinateur)        │
└───────────┬─────────────┘
            │
    ┌───────┴────────┐
    │                │
    ▼                ▼
┌─────────────┐  ┌──────────────┐
│ PDFReader   │  │ PDFAnalyzer  │
│   Agent     │  │    Agent     │
└─────────────┘  └──────────────┘
                        │
                        ▼
                 ┌──────────────┐
                 │PDFSummarizer │
                 │    Agent     │
                 └──────────────┘
```

Chaque agent est autonome et peut être utilisé indépendamment ou via l'orchestrateur.

## Avantages du Système Multi-Agents

1. **Modularité** : Chaque agent a une responsabilité unique
2. **Réutilisabilité** : Les agents peuvent être utilisés séparément
3. **Extensibilité** : Facile d'ajouter de nouveaux agents
4. **Maintenabilité** : Code organisé et facile à maintenir
5. **Scalabilité** : Traitement efficace de nombreux documents

## Limitations

- Nécessite PyPDF2 pour la lecture de PDFs
- L'extraction de texte dépend de la qualité du PDF
- Les PDFs scannés (images) ne sont pas supportés sans OCR
- Le résumé est extractif (pas de génération de texte)

## Améliorations Futures

- [ ] Support OCR pour PDFs scannés
- [ ] Résumé abstractif avec LLM
- [ ] Extraction de tableaux et graphiques
- [ ] Support de formats additionnels (DOCX, EPUB)
- [ ] Interface web pour utilisation interactive
- [ ] Traitement parallèle pour de grands lots
- [ ] Cache pour éviter le retraitement

## Contribution

Pour contribuer au projet :
1. Créez une nouvelle branche
2. Implémentez vos modifications
3. Testez soigneusement
4. Soumettez une pull request

## Licence

Ce projet est fourni tel quel pour usage éducatif et de recherche.

## Support

Pour toute question ou problème, veuillez consulter la documentation ou créer une issue.

---

Créé avec ❤️ pour le traitement intelligent de documents PDF
