
# pronouns are in order of F S T l aka meaning first, second, third, done
#named after ex: he,him,his,hes

# init -100:

# windows

default osp = ["he","him","his","his","he's","she","her","her","hers","she's",]

# profam meaning pronoun family
init python:
    def getpronoun(gender: int, profam: int):
        global osp
        return osp[profam + 5 * gender]


# # linux
# default linprof = ["none"]
# default linpros = ["none"]
# default linprot = ["none"]
# default linprol = ["none"]

# # mac
# default macprof = ["none"]
# default macpros = ["none"]
# default macprot = ["none"]
# default macprol = ["none"]


# # android
# default andprof = ["none"]
# default andpros = ["none"]
# default andprot = ["none"]
# default andprol = ["none"]


# # redstar
# default redprof = ["none"]
# default redpros = ["none"]
# default redprot = ["none"]
# default redprol = ["none"]

# # templeOS
# default temprof = ["none"]
# default tempros = ["none"]
# default temprot = ["none"]
# default temprol = ["none"]

# # unix
# default temlprof = ["none"]
# default temlpros = ["none"]
# default temlprot = ["none"]
# default temlprol = ["none"]

# # haiku
# default haiprof = ["none"]
# default haipros = ["none"]
# default haiprot = ["none"]
# default haiprol = ["none"]

# # dos
# default dosprof = ["none"]
# default dospros = ["none"]
# default dosprot = ["none"]
# default dosprol = ["none"]

# # bsd
# default bsdprof = ["none"]
# default bsdpros = ["none"]
# default bsdprot = ["none"]
# default bsdprol = ["none"]

# # beos
# default beosprof = ["none"]
# default beospros = ["none"]
# default beosprot = ["none"]
# default beosprol = ["none"]

# # amiga
# default amiprof = ["none"]
# default amipros = ["none"]
# default amiprot = ["none"]
# default amiprol = ["none"]
