# git-hcs-python Learning Space

Dieses Repo ist ein Starter für den Lernpfad mit:
- Python, Pandas, NumPy, Matplotlib
- Jupyter Notebooks (empfohlen: JupyterLab)
- Tests mit pytest
- Automatisierung mit GitHub Actions
- GitHub Copilot als Co-Programmierer

Empfohlene Nutzung:
1. Erstelle eine virtuelle Umgebung:
   - python -m venv .venv
   - .venv\Scripts\activate (Windows)
2. Installiere Abhängigkeiten:
   - pip install -r requirements.txt
3. Entwickle in src/, schreibe Tests in tests/ und verwende notebooks/ für Explorative Arbeit.
4. Pre-commit Hook installieren:
   - pip install pre-commit
   - pre-commit install

Ziele:
- Kleine, testbare Module in src/
- Explorative Notebooks in notebooks/
- CI führt Tests und Notebooks aus