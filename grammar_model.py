# grammar_model.py
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import nltk
from nltk.tokenize import sent_tokenize

class GrammarCorrector:
    MAX_SENTENCES = 10

    def __init__(self):
        self.model_name = "vennify/t5-base-grammar-correction"
        print("Loading model and tokenizer...")
        self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)
        print("Model loaded successfully!")

    def correct(self, text: str) -> str:
        """Correct a single sentence."""
        input_text = f"correct grammar: {text}"
        inputs = self.tokenizer(input_text, return_tensors="pt", truncation=True)

        outputs = self.model.generate(
            input_ids=inputs.input_ids,
            attention_mask=inputs.attention_mask,
            max_new_tokens=64,
            num_beams=4,
            early_stopping=True,
            no_repeat_ngram_size=2
        )
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

    def correct_paragraph(self, text: str) -> str:
        """
        Correct multi-sentence input safely.
        """

        sentences = sent_tokenize(text)

        if len(sentences) == 0:
            return ""

        if len(sentences) > self.MAX_SENTENCES:
            raise ValueError(
                f"Too many sentences ({len(sentences)}). "
                f"Please limit input to {self.MAX_SENTENCES} sentences."
            )

        corrected_sentences = []

        for sentence in sentences:
            corrected = self.correct(sentence)
            corrected_sentences.append(corrected)

        return " ".join(corrected_sentences)
