words = [
    "ver",          # 149
    "mar",          # 99
    "año",          # 73
    "ciudad",       # 70
    "casa",         # 57
    "día",          # 57
    "sol",          # 53
    "tarde",        # 53
    "niño",         # 39
    "tiempo",       # 38
    "restaurante",  # 35
    "mañana",       # 35
    "caballo",      # 34
    "bicicleta",    # 32
    "libro",        # 30
    "río",          # 30
    "computadora",  # 26
    "amigo",        # 25
    "comer",        # 24
    "coche",        # 21
    "pez",          # 20
    "noche",        # 20
    "pollo",        # 19
    "pie",          # 18
    "semana",       # 18
    "corazón",      # 17
    "nuevo",        # 16
    "tienda",       # 14
    "mano",         # 14
    "trabajo",      # 14
    "té",           # 13
    "cabeza",       # 13
    "problema",     # 13
    "parque",       # 12
    "teléfono",     # 12
    "escuela",      # 11
    "vaca",         # 11
    "escribir",     # 11
    "dinero",       # 11
    "café",         # 10
    "grande",       # 10
    "fruta",        # 9
    "familia",      # 9
    "carne",        # 7
    "mesa",         # 7
    "estrella",     # 7
    "tierra",       # 7
    "ojo",          # 7
    "rápido",       # 7
    "gato"          # 6
]
#l=[0]*50
#d=dict(zip(words,l))
word_dict={}
d_f={}
for word in words:
    d_f[word]=[]
with open("line_index_male.tsv",encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        parts=line.split("\t")
        audio_id = parts[0]
        sentence=parts[1].lower()
        sentence_words=sentence.split()
        for word in words:
            if word in sentence_words:
                d_f[word].append(audio_id)
print(d_f)