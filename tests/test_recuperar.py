"""Testes da especificação v1 (SPEC.md). Frases descartáveis, sem valor.

Rodar: python3 -m unittest discover -s tests -v
Cada derivação PBKDF2 de 4 milhões de iterações leva ~1-2s; a suíte
inteira fica abaixo de um minuto.
"""
import importlib.util
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location(
    "recuperar", os.path.join(ROOT, "recuperar.py"))
rec = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rec)

ABANDON = ["abandon"] * 23 + ["art"]
TEST_PHRASE = ("ship cushion range mixture grit custom paper antenna charge "
               "remind violin alone attack elegant robot barely reveal "
               "document green wish festival antique rookie ribbon").split()


class TestSpecVectors(unittest.TestCase):
    def test_vector_1(self):
        data = rec.encrypt_words(ABANDON, "1234567", salted=False)
        self.assertEqual(
            data.hex(),
            "73eef6003329452687c9d0f5eceb6b35a6d16aa24084ff0a265d0a1b697e5cd4")

    def test_vector_2(self):
        data = rec.encrypt_words(TEST_PHRASE, "teste123", salted=False)
        self.assertEqual(
            data.hex(),
            "7c81a7105f3672924bf279b5b2f691fe1e227053f5329c6560049a55693f44bc")

    def test_wrong_password_vector(self):
        data = bytes.fromhex(
            "73eef6003329452687c9d0f5eceb6b35a6d16aa24084ff0a265d0a1b697e5cd4")
        words = rec.decrypt_data(data, "1234567x")
        self.assertEqual(
            words,
            ("island predict wisdom bamboo divorce tobacco imitate kind noble "
             "estate table door problem pill rare position busy awake team "
             "waste holiday grape spread swing").split())


class TestRoundTrip(unittest.TestCase):
    def test_deterministic_roundtrip_and_size(self):
        data = rec.encrypt_words(TEST_PHRASE, "Ab3!xYz", salted=False)
        self.assertEqual(len(data), 32)
        self.assertEqual(rec.decrypt_data(data, "Ab3!xYz"), TEST_PHRASE)
        # determinístico: mesma entrada, mesmo arquivo
        self.assertEqual(rec.encrypt_words(TEST_PHRASE, "Ab3!xYz",
                                           salted=False), data)

    def test_salted_roundtrip_and_size(self):
        a = rec.encrypt_words(TEST_PHRASE, "Ab3!xYz", salted=True)
        b = rec.encrypt_words(TEST_PHRASE, "Ab3!xYz", salted=True)
        self.assertEqual(len(a), 48)
        self.assertNotEqual(a, b)  # sal aleatório
        self.assertEqual(rec.decrypt_data(a, "Ab3!xYz"), TEST_PHRASE)
        self.assertEqual(rec.decrypt_data(b, "Ab3!xYz"), TEST_PHRASE)

    def test_wrong_password_gives_other_valid_phrase(self):
        data = rec.encrypt_words(TEST_PHRASE, "senha-certa", salted=False)
        wrong = rec.decrypt_data(data, "senha-errada")
        self.assertEqual(len(wrong), 24)
        self.assertNotEqual(wrong, TEST_PHRASE)
        # frase válida: checksum confere (ida e volta pela entropia)
        entropy = rec.mnemonic_to_entropy(wrong)
        self.assertEqual(rec.entropy_to_mnemonic(entropy), wrong)

    def test_nfc_normalisation(self):
        composed = "caf\u00e9-senha"       # é como um codepoint
        decomposed = "cafe\u0301-senha"    # e + acento combinante
        a = rec.encrypt_words(ABANDON, composed, salted=False)
        b = rec.encrypt_words(ABANDON, decomposed, salted=False)
        self.assertEqual(a, b)


class TestWordlist(unittest.TestCase):
    def test_wordlist_shape(self):
        self.assertEqual(len(rec.WORDS), 2048)
        self.assertEqual(rec.WORDS[0], "abandon")
        self.assertEqual(rec.WORDS[-1], "zoo")
        self.assertEqual(len(set(rec.WORDS)), 2048)

    def test_zero_entropy_vector(self):
        self.assertEqual(rec.entropy_to_mnemonic(bytes(32)), ABANDON)


if __name__ == "__main__":
    unittest.main()
