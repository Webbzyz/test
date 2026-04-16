print("Hello, Git")

def dna_complement(sequence):
    complement = {
        'A': 'T',
        'T': 'A',
        'C': 'G',
        'G': 'C'
    }
    
    result = ""
    for base in sequence:
        result += complement.get(base.upper(), base)
    
    return result

print(dna_complement("ATCG"))

