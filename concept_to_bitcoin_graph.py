import networkx as nx


def word_to_concept(word: str) -> str:
    """Map a word to an abstract concept."""
    concepts = {
        "energy": "computational power",
        "currency": "blockchain",
        "information": "transaction data",
        "particle": "quantum computation",
    }
    return concepts.get(word.lower(), "unknown concept")


def concept_to_bitcoin_action(concept: str) -> str:
    """Translate a concept into a Bitcoin-related action."""
    if concept == "blockchain":
        return "Blockchain interaction: Validate transactions"
    if concept == "computational power":
        return "Mining: Proof of Work"
    if concept == "transaction data":
        return "Transaction creation and broadcast"
    if concept == "quantum computation":
        return "Quantum-resistant algorithms"
    return "No specific Bitcoin action found"


def particle_to_computation(particle: str) -> str:
    """Represent particle behavior in a Bitcoin-inspired abstraction."""
    particle_behaviors = {
        "electron": "data flow in Bitcoin transaction",
        "photon": "light-speed blockchain communication",
        "quark": "quantum cryptography in future Bitcoin protocols",
    }
    return particle_behaviors.get(particle.lower(), "unknown computation")


def build_system_graph(words):
    """Create a graph linking words, concepts, Bitcoin actions and particles."""
    graph = nx.Graph()
    for word in words:
        concept = word_to_concept(word)
        bitcoin_action = concept_to_bitcoin_action(concept)
        particle_computation = particle_to_computation(word)

        graph.add_node(word, concept=concept,
                       bitcoin_action=bitcoin_action,
                       particle_computation=particle_computation)
        graph.add_edge(word, concept)
        graph.add_edge(concept, bitcoin_action)
        graph.add_edge(concept, particle_computation)
    return graph


def display_graph(graph):
    """Print the graph in a human-readable form."""
    for node in graph.nodes:
        attrs = graph.nodes[node]
        print(f"Word: {node}")
        print(f"Concept: {attrs['concept']}")
        print(f"Bitcoin Action: {attrs['bitcoin_action']}")
        print(f"Particle Computation: {attrs['particle_computation']}")
        print("-" * 40)


if __name__ == "__main__":
    words = ["energy", "currency", "information", "particle"]
    g = build_system_graph(words)
    display_graph(g)
