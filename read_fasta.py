from Bio.SeqUtils import GC, MeltingTemp as mt
from Bio.Seq import Seq

seq = Seq("ATCGATCGATCG")
print("GC%:", GC(seq))
print("Tm (Wallace):", mt.Tm_Wallace(seq))
