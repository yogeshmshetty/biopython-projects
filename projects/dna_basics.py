from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
print("DNA Sequence: ", dna)
print("Complement:   ", dna.complement())
print("Reverse Comp: ", dna.reverse_complement())
print("mRNA:         ", dna.transcribe())
print("Protein:      ", dna.translate(to_stop=True))
print(f"GC Content:    {gc_fraction(dna) * 100:.2f}%")