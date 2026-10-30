"""Testes dos validadores de formato do Social Media (textos SINTÉTICOS)."""

import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))

from beekeeper import conteudo  # noqa: E402

DADOS = RAIZ / "tests" / "dados"


def erros(oc):
    return [o.detalhe for o in oc if o.nivel == "erro"]


def carrossel(n, cta=True, titulo="Título curto e direto"):
    blocos = [f"## Slide {i}\nTítulo: {titulo} {i}\nApoio: uma ideia." for i in range(1, n)]
    blocos.append(f"## Slide {n}\nTítulo: {'Chame no WhatsApp' if cta else 'Obrigado'}\n")
    return "\n\n".join(blocos)


class Carrossel(unittest.TestCase):
    def test_exemplo_valido(self):
        texto = (DADOS / "carrossel_SINTETICO.md").read_text(encoding="utf-8")
        self.assertEqual(conteudo.validar_carrossel(texto), [])
        self.assertEqual(len(conteudo.slides(texto)), 6)

    def test_quantidade_de_slides(self):
        self.assertEqual(erros(conteudo.validar_carrossel(carrossel(8))), [])
        self.assertTrue(erros(conteudo.validar_carrossel(carrossel(5))))
        self.assertTrue(erros(conteudo.validar_carrossel(carrossel(9))))

    def test_cta_final(self):
        self.assertIn("último slide sem chamada para ação", erros(conteudo.validar_carrossel(carrossel(6, cta=False))))

    def test_titulo_longo_e_slide_sem_titulo(self):
        oc = conteudo.validar_carrossel(carrossel(6, titulo=" ".join(["palavra"] * 13)))
        self.assertTrue(any("palavras" in o.detalhe for o in oc if o.nivel == "alerta"))
        sem = carrossel(6).replace("Título: Título curto e direto 3", "")
        self.assertIn("slide 3 sem 'Título:'", erros(conteudo.validar_carrossel(sem)))

    def test_ordem(self):
        texto = carrossel(6).replace("## Slide 2", "## Slide 7")
        self.assertIn("slides fora de ordem ou com número repetido", erros(conteudo.validar_carrossel(texto)))


class Roteiro(unittest.TestCase):
    def test_exemplo_valido(self):
        texto = (DADOS / "roteiro_SINTETICO.md").read_text(encoding="utf-8")
        self.assertEqual(conteudo.validar_roteiro(texto), [])

    def test_parte_faltando_e_ordem(self):
        texto = (DADOS / "roteiro_SINTETICO.md").read_text(encoding="utf-8")
        self.assertTrue(any("faltam partes: ponto central" in e
                            for e in erros(conteudo.validar_roteiro(texto.replace("## Ponto central", "## Meio")))))
        trocado = texto.replace("## Gancho", "## TEMP").replace("## Fechamento", "## Gancho").replace("## TEMP",
                                                                                                    "## Fechamento")
        self.assertIn("partes fora da ordem do playbook", erros(conteudo.validar_roteiro(trocado)))

    def test_terceira_pessoa(self):
        texto = "\n".join(f"## {p}\nA oficina resolve o problema do freio com qualidade." for p in
                          ["Gancho", "Desenvolvimento", "Ponto central", "Pré-conclusão", "Fechamento"])
        self.assertTrue(any("primeira pessoa" in e for e in erros(conteudo.validar_roteiro(texto))))

    def test_bordoes_curtos(self):
        texto = "\n".join(f"## {p}\nEu resolvo. Qualidade total. Preço justo. Venha já." for p in
                          ["Gancho", "Desenvolvimento", "Ponto central", "Pré-conclusão", "Fechamento"])
        self.assertTrue(any("bordão" in o.detalhe for o in conteudo.validar_roteiro(texto)))


class Legenda(unittest.TestCase):
    def test_limites(self):
        self.assertTrue(erros(conteudo.validar_legenda("a" * 2201)))
        self.assertEqual(conteudo.validar_legenda("a" * 2200), [])
        self.assertTrue(erros(conteudo.validar_youtube("a" * 5001)))

    def test_repeticao_do_roteiro(self):
        roteiro = (DADOS / "roteiro_SINTETICO.md").read_text(encoding="utf-8")
        copia = ("Quando a pastilha começa a acabar, ela faz um chiado agudo.\n"
                 "Se você deixa passar, o metal da pastilha encosta no disco e aí o conserto que era simples fica "
                 "bem mais caro.")
        self.assertTrue(conteudo.repeticao(copia, roteiro))
        nova = "Revisão de freio a cada 10 mil km evita surpresa na estrada. Agende pelo WhatsApp com antecedência."
        self.assertEqual(conteudo.repeticao(nova, roteiro), [])


if __name__ == "__main__":
    unittest.main()
