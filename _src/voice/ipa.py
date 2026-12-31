import espeakng_loader as l; from phonemizer.backend.espeak.wrapper import EspeakWrapper as Wr
Wr.set_library(l.get_library_path()); Wr.set_data_path(l.get_data_path())
from phonemizer import phonemize
