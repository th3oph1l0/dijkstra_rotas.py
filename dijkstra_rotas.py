import heapq

class GrafoRotas:
    def __init__(self):
        # Lista de Adjacência: { 'Vertice': [('Vizinho', peso), ...] }
        self.adjacencias = {}

    def adicionar_local(self, local):
        if local not in self.adjacencias:
            self.adjacencias[local] = []

    def adicionar_rota(self, origem, destino, distancia_km, bidirecional=True):
        self.adicionar_local(origem)
        self.adicionar_local(destino)
        self.adjacencias[origem].append((destino, distancia_km))
        if bidirecional:
            self.adjacencias[destino].append((origem, distancia_km))

    def dijkstra(self, inicio, fim):
        # Inicializa todas as distâncias como infinito
        distancias = {local: float('inf') for local in self.adjacencias}
        distancias[inicio] = 0

        # Dicionário para reconstruir o menor caminho percorrido
        anteriores = {local: None for local in self.adjacencias}

        # Fila de prioridade (Min-Heap): armazena tuplas (distancia_acumulada, vertice_atual)
        fila_prioridade = [(0, inicio)]

        while fila_prioridade:
            dist_atual, local_atual = heapq.heappop(fila_prioridade)

            # Otimização: se chegamos ao destino, podemos encerrar a busca
            if local_atual == fim:
                break

            # Ignora entradas desatualizadas na fila de prioridade
            if dist_atual > distancias[local_atual]:
                continue

            # Explora os vizinhos (arestas incidentes)
            for vizinho, peso in self.adjacencias[local_atual]:
                nova_distancia = dist_atual + peso

                # Passo de Relaxamento: encontrou um caminho mais curto
                if nova_distancia < distancias[vizinho]:
                    distancias[vizinho] = nova_distancia
                    anteriores[vizinho] = local_atual
                    heapq.heappush(fila_prioridade, (nova_distancia, vizinho))

        return self._reconstruir_caminho(anteriores, inicio, fim), distancias[fim]

    def _reconstruir_caminho(self, anteriores, inicio, fim):
        caminho = []
        atual = fim
        while atual is not None:
            caminho.append(atual)
            atual = anteriores[atual]
        caminho.reverse()

        # Verifica se existe caminho válido entre início e fim
        if caminho[0] == inicio:
            return caminho
        return []


# --- EXECUÇÃO E CASOS DE TESTE (Para demonstrar no vídeo) ---
if __name__ == "__main__":
    mapa = GrafoRotas()

    # Criando a rede de entrega (Vértices = Bairros/Pontos, Arestas = Distância em km)
    mapa.adicionar_rota("Centro", "Bairro A", 4)
    mapa.adicionar_rota("Centro", "Bairro B", 2)
    mapa.adicionar_rota("Bairro B", "Bairro A", 1)
    mapa.adicionar_rota("Bairro A", "Bairro C", 5)
    mapa.adicionar_rota("Bairro B", "Bairro C", 8)
    mapa.adicionar_rota("Bairro B", "Bairro D", 10)
    mapa.adicionar_rota("Bairro C", "Bairro D", 2)
    mapa.adicionar_rota("Bairro C", "Destino Final", 6)
    mapa.adicionar_rota("Bairro D", "Destino Final", 3)

    print("=== ESTRUTURA DO GRAFO (LISTA DE ADJACÊNCIA) ===")
    for local, conexoes in mapa.adjacencias.items():
        print(f"{local} -> {conexoes}")

    print("\n=== TESTE 1: ROTA OTIMIZADA ===")
    origem, destino = "Centro", "Destino Final"
    rota, km_total = mapa.dijkstra(origem, destino)
    print(f"De '{origem}' até '{destino}':")
    print(f"Menor caminho: {' -> '.join(rota)}")
    print(f"Distância total: {km_total} km")

    print("\n=== TESTE 2: PONTO ISOLADO (Sem conexão) ===")
    mapa.adicionar_local("Ilha Isolada")
    rota_inv, km_inv = mapa.dijkstra("Centro", "Ilha Isolada")
    if not rota_inv:
        print("Não existe rota possível até 'Ilha Isolada' (Distância: Infinita).")