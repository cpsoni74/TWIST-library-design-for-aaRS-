#aaRS twist
import csv
import pandas as pd

def twist_randomize(codons, pos): 
    table = { 
        'ATT':'I', 'ATG':'M', 'ACC':'T', 'AAC':'N', 'AAA':'K', 'AGC':'S', 
        'CGT':'R', 'CTG':'L', 'CCG':'P', 'CAT':'H', 'CAG':'Q', 'GTG':'V', 
        'GCG':'A', 'GAT':'D', 'GAA':'E', 'GGC':'G', 'TTT':'F', 
        'TAT':'Y', 'TGC':'C', 'TGG':'W', 
    } 
    
    twist_lib = []
    for i in table:
        codons[pos] = i 
        #print (codons)
        lib_mem = ''.join(codons)
        twist_lib.append(lib_mem)
    #print (twist_lib)
    #print ('------------------')

    return twist_lib

def twist_translate(AA,pos): 
    table = { 
        'I':'ATT', 'M':'ATG', 'T':'ACC', 'N':'AAC', 'K':'AAA', 'S':'AGC', 
        'R':'CGT', 'L':'CTG', 'P':'CCG', 'H':'CAT', 'Q':'CAG', 'V':'GTG', 
        'A':'GCG', 'D':'GAT', 'E':'GAA', 'G':'GGC', 'F':'TTT', 
        'Y':'TAT', 'C':'TGC', 'W':'TGG', 
    } 
    
    print (AA, pos)
    print (table[AA[pos]])
    return (table[AA[pos]])
    
