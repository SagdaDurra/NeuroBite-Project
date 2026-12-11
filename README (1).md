# NeuroBite | AI Smart Kitchen & MasterChef

NeuroBite is a team-built AI project that brings classical artificial intelligence algorithms into a kitchen-inspired environment. It combines recipe search, meal-plan optimization, adversarial games, and interactive algorithm visualization in a single Streamlit application.

**[Try NeuroBite live](https://neurobite-project-t8weonfkuqscfpxfpl3y3q.streamlit.app/)** · **[Technical Documentation](docs/NeuroBite_Technical_Documentation.pdf)**

## Features

| Mode | What it does |
| --- | --- |
| Virtual Fridge | Select ingredients and explore which meals are feasible. |
| Search Relay | Find preparation paths using DFS, BFS, DLS, UCS, or A*, with search-tree visualization. |
| Benchmark | Compare all five search algorithms by path cost, explored nodes, runtime, and memory usage. |
| Showdown Game | Explore competitive ingredient selection with Minimax, alpha-beta pruning, and Monte Carlo Tree Search (MCTS). |
| Smart Diet | Generate daily meal plans using a Genetic Algorithm based on calorie, protein, and budget targets. |

## Tech Stack

- **Python** — core algorithms, data, and application logic.
- **Streamlit** — interactive web interface and application server.
- **Graphviz** — search-tree representation and visualization.
- **pytest** — automated unit and integration testing.
- **Streamlit Community Cloud** — deployment and hosting.

## Run Locally

Clone the repository and install the dependencies:

```bash
git clone https://github.com/SagdaDurra/NeuroBite-Project.git
cd NeuroBite-Project
python -m pip install -r requirements.txt
```

Install [Graphviz](https://graphviz.org/download/) and make sure its executable is available on your system PATH for graph rendering. The project was tested locally using Python 3.15.

Start the application:

```bash
python -m streamlit run app.py
```

Open `http://localhost:8501` (or the URL displayed in your terminal).

## Project Structure

```text
NeuroBite-Project/
├── app.py                 # Streamlit entry point
├── src/
│   ├── Data/              # Ingredients, meals, and cooking rules
│   ├── Search/            # Search algorithms and metrics
│   ├── Diet/              # Genetic Algorithm
│   ├── Game/              # Game logic and AI opponents
│   └── UI/                # Interface and service layer
├── tests/                 # Automated tests
├── docs/                  # Technical documentation
├── .streamlit/            # Streamlit configuration
├── requirements.txt
└── pytest.ini
```

## Testing

```bash
python -m pytest -q
```

The final local validation recorded **287 passing tests** across the search, diet, game, and UI service modules.

## Team

**Team Lead:** Ziad Ghoraba

**Team Members:**

- Omar Eldeeb
- Radwan Salah
- Mohamed Adel
- Sarah Elgazzar
- Aya Elhebian
- Nada Abd Elriheem
- Sagda Durra

Developed collaboratively as an Artificial Intelligence course project at the Faculty of Computers and Informatics, Tanta University.
