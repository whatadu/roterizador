"""Módulo principal do roterizador."""

import math
from dataclasses import dataclass, field
from typing import List, Tuple


@dataclass
class Ponto:
    nome: str
    lat: float
    lon: float


@dataclass
class Roterizador:
    pontos: List[Ponto] = field(default_factory=list)

    def adicionar_ponto(self, nome: str, lat: float, lon: float) -> None:
        self.pontos.append(Ponto(nome=nome, lat=lat, lon=lon))

    def _distancia(self, a: Ponto, b: Ponto) -> float:
        """Distância em km usando a fórmula de Haversine."""
        R = 6371
        dlat = math.radians(b.lat - a.lat)
        dlon = math.radians(b.lon - a.lon)
        x = math.sin(dlat / 2) ** 2 + math.cos(math.radians(a.lat)) * math.cos(
            math.radians(b.lat)
        ) * math.sin(dlon / 2) ** 2
        c = 2 * math.atan2(math.sqrt(x), math.sqrt(1 - x))
        return R * c

    def calcular_rota(self) -> List[str]:
        """Retorna a ordem de visita usando nearest-neighbor heuristic."""
        if not self.pontos:
            return []

        nao_visitados = list(self.pontos)
        rota = [nao_visitados.pop(0)]

        while nao_visitados:
            atual = rota[-1]
            proximo = min(nao_visitados, key=lambda p: self._distancia(atual, p))
            nao_visitados.remove(proximo)
            rota.append(proximo)

        return [p.nome for p in rota]
