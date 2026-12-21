import io
import json
import unittest
from zipfile import ZipFile
from scripts import ficha, pacote


class Ficha(unittest.TestCase):
    def test_apenas_cabecalho_sem_respostas(self):
        esperado = ficha.MODELO.read_text(encoding='utf-8').replace(
            'NOME — DATA', 'A — B').replace('NOME · DATA', 'A · B')
        self.assertEqual(ficha.render({'nome':'A', 'data':'B'}), esperado)

    def test_identificacao_opcional(self):
        self.assertIn('<span> · </span>', ficha.render({}))

    def test_campos(self):
        self.assertEqual(len(set(ficha.CAMPOS)), 32)
        for campo in ficha.CAMPOS:
            with self.subTest(campo=campo):
                valor = '2' if campo.endswith(('_nota', '_prioridade')) else 'Único'
                html = ficha.render({campo: valor})
                self.assertEqual(html.count('>' + valor + '<'), 1)

    def test_notas_validas(self):
        for nota in (0, '7,5', 8.5, 10):
            self.assertIn(f'class="v">{nota}<', ficha.render({'mental_nota':nota}))

    def test_notas_invalidas(self):
        for nota in (-1, 11, 'NaN', '10,1', True, '7/10'):
            with self.assertRaises(ValueError):
                ficha.render({'fisica_nota':nota})

    def test_prioridade_parcial(self):
        html = ficha.render({'familia_prioridade':1})
        self.assertEqual(html.count('Prioridade: <b>&nbsp;'), 2)
        self.assertIn('Prioridade: <b>1</b>', html)

    def test_prioridade_invalida(self):
        for valores in ({'trabalho_prioridade':0}, {'familia_prioridade':4},
                        {'familia_prioridade':1,'pessoal_prioridade':'1'}):
            with self.assertRaises(ValueError):
                ficha.render(valores)

    def test_lacuna_nao_sei(self):
        html = ficha.render({'deep_dive':'não sei'})
        self.assertEqual(html.count('class="answer"></div>'), 8)
        self.assertIn('class="answer">não sei</div>', html)

    def test_respostas_sao_texto(self):
        html = ficha.render({'nome':'DATA & NOME', 'conquista':'<script>1</script>'})
        self.assertNotIn('<script>', html)
        self.assertIn('&lt;script&gt;1&lt;/script&gt;', html)
        self.assertEqual(html.count('DATA &amp; NOME'), 2)

    def test_fora_da_ficha(self):
        with self.assertRaises(ValueError):
            ficha.render({'feedback':'x'})


class Pacote(unittest.TestCase):
    def setUp(self):
        self.arquivo = io.BytesIO()
        pacote.montar(self.arquivo)
        self.zip = ZipFile(self.arquivo)
        self.addCleanup(self.zip.close)

    def test_integridade(self):
        self.assertIsNone(self.zip.testzip())
        self.assertEqual(len(self.zip.namelist()), 7)
        self.assertEqual(self.zip.read(pacote.PASTA+'ficha-5porcento-template.html'),
                         ficha.MODELO.read_bytes())
        self.assertIn(pacote.PASTA+'scripts/ficha.py', self.zip.namelist())
        self.assertIn(pacote.PASTA+'README.md', self.zip.namelist())

    def test_manifestos(self):
        m = json.loads(self.zip.read('plugin.json'))
        c = json.loads(self.zip.read('.codex-plugin/plugin.json'))
        self.assertEqual(m['extensions']['com.openai']['interface'], c['interface'])
        for k in ('name','version','description'):
            self.assertEqual(m[k], c[k])
        self.assertEqual(m['name'], 'coach-5-shelters')
        self.assertNotIn('author', m)
        self.assertNotIn('author', c)
        self.assertEqual(len(c['interface']['defaultPrompt']), 3)

    def test_mesmas_instrucoes(self):
        md = (pacote.BASE / 'instrucoes-coach-5porcento.md').read_bytes()
        self.assertEqual(self.zip.read(pacote.PASTA+'SKILL.md'), pacote.TOPO.encode()+md)
        self.assertEqual(self.zip.read(pacote.PASTA+'instrucoes-coach-5porcento.txt'), md)
        self.assertIn(json.loads(self.zip.read('plugin.json'))['version'], md.decode().splitlines()[0])

    def test_reprodutivel(self):
        copia = io.BytesIO()
        pacote.montar(copia)
        self.assertEqual(self.arquivo.getvalue(), copia.getvalue())
