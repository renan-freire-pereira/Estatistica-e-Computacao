import csv
import statistics

dados = []
# Dicionário: { "CO_CURSO": ("CO_CATEGAD", "CO_GRUPO") }
codCursoInfo = {}

# Para cálculo da média:
somatorio_notas_estudantes_publica = 0.0
somatorio_notas_estudantes_privada = 0.0
inscritos_publica = 0
inscritos_privada = 0

somatorio_grupos_privada = {}   # { "CO_GRUPO": somatorio }
inscritos_grupos_privada = {}   # { "CO_GRUPO": inscritos }

somatorio_grupos_publica = {}   # { "CO_GRUPO": somatorio }
inscritos_grupos_publica = {}   # { "CO_GRUPO": inscritos }

# Mapeia CO_GRUPO -> índice da lista (0 a 16)
mapa_grupos = {
    "1": 0,    # ADMINISTRAÇÃO
    "2": 1,    # DIREITO
    "13": 2,   # CIÊNCIAS ECONÔMICAS
    "18": 3,   # PSICOLOGIA
    "22": 4,   # CIÊNCIAS CONTÁBEIS
    "26": 5,   # DESIGN
    "81": 6,   # RELAÇÕES INTERNACIONAIS
    "84": 7,   # TECNOLOGIA EM MARKETING
    "85": 8,   # TECNOLOGIA EM PROCESSOS GERENCIAIS
    "86": 9,   # TECNOLOGIA EM GESTÃO DE RECURSOS HUMANOS
    "87": 10,  # TECNOLOGIA EM GESTÃO FINANCEIRA
    "93": 11,  # TECNOLOGIA EM GESTÃO COMERCIAL
    "94": 12,  # TECNOLOGIA EM LOGÍSTICA
    "104": 13, # TECNOLOGIA EM DESIGN GRÁFICO
    "106": 14, # TECNOLOGIA EM GESTÃO PÚBLICA
    "803": 15, # JORNALISMO
    "804": 16, # PUBLICIDADE E PROPAGANDA
}

# Cria 17 listas vazias independentes
notas_grupos_privada = [[] for _ in range(len(mapa_grupos))]
notas_grupos_publica = [[] for _ in range(len(mapa_grupos))]

# Resultados finais
media_por_curso_publica = [0.0] * len(mapa_grupos)
media_por_curso_privada = [0.0] * len(mapa_grupos)
contador_publica_nota_superior = 0
cursos_publica_superior = []


# 1. Lê o arq1 (cadastro do curso: CO_CURSO, CO_CATEGAD e CO_GRUPO)
def leitura_arq1():
    with open("../microdados2025_arq1.csv", "r", newline="", encoding="latin1") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        for linha in leitor:
            cod_curso = linha["CO_CURSO"]
            cod_categad = linha["CO_CATEGAD"]
            cod_grupo = linha["CO_GRUPO"]
            codCursoInfo[cod_curso] = (cod_categad, cod_grupo)


# 2. Lê o arq3 (notas dos estudantes: CO_CURSO e NT_GER)
def leitura_arq3():
    with open("../microdados2025_arq3.csv", "r", newline="", encoding="latin1") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=";")
        for linha in leitor:
            dados.append(linha)


# 3. Processa os dados cruzando pelo CO_CURSO
def processamento():
    global somatorio_notas_estudantes_publica, somatorio_notas_estudantes_privada
    global inscritos_publica, inscritos_privada

    for linha in dados:
        cod_curso = linha["CO_CURSO"]

        if cod_curso not in codCursoInfo:
            continue

        categ_str, codigo_grupo = codCursoInfo[cod_curso]

        if codigo_grupo not in mapa_grupos:
            continue

        nota_str = linha["NT_GER"].replace(",", ".").strip()
        if not nota_str:
            continue
        nota = float(nota_str)
        if nota <= 0:
            continue

        categ = int(categ_str)
        indice = mapa_grupos[codigo_grupo]

        if categ <= 3:  # Pública (1, 2, 3)
            somatorio_notas_estudantes_publica += nota
            inscritos_publica += 1

            somatorio_grupos_publica[codigo_grupo] = somatorio_grupos_publica.get(codigo_grupo, 0.0) + nota
            inscritos_grupos_publica[codigo_grupo] = inscritos_grupos_publica.get(codigo_grupo, 0) + 1

            notas_grupos_publica[indice].append(nota)

        elif categ <= 5:  # Privada (4, 5)
            somatorio_notas_estudantes_privada += nota
            inscritos_privada += 1

            somatorio_grupos_privada[codigo_grupo] = somatorio_grupos_privada.get(codigo_grupo, 0.0) + nota
            inscritos_grupos_privada[codigo_grupo] = inscritos_grupos_privada.get(codigo_grupo, 0) + 1

            notas_grupos_privada[indice].append(nota)


# 4. Calcula e exibe todos os resultados
def resultados_com_statistics():
    global contador_publica_nota_superior

    # Achata as 17 listas em uma lista linear única para os cálculos gerais
    todas_notas_publica = [nota for grupo in notas_grupos_publica for nota in grupo]
    todas_notas_privada = [nota for grupo in notas_grupos_privada for nota in grupo]

    # --- 1. Resumo Geral (Tendência Central + Dispersão) ---
    media_geral_publica = somatorio_notas_estudantes_publica / inscritos_publica if inscritos_publica else 0
    media_geral_privada = somatorio_notas_estudantes_privada / inscritos_privada if inscritos_privada else 0

    mediana_geral_publica = statistics.median(todas_notas_publica) if todas_notas_publica else 0
    mediana_geral_privada = statistics.median(todas_notas_privada) if todas_notas_privada else 0

    dp_publica = statistics.stdev(todas_notas_publica) if len(todas_notas_publica) > 1 else 0
    var_publica = statistics.variance(todas_notas_publica) if len(todas_notas_publica) > 1 else 0
    amp_publica = (max(todas_notas_publica) - min(todas_notas_publica)) if todas_notas_publica else 0
    cv_publica = (dp_publica / media_geral_publica * 100) if media_geral_publica else 0

    dp_privada = statistics.stdev(todas_notas_privada) if len(todas_notas_privada) > 1 else 0
    var_privada = statistics.variance(todas_notas_privada) if len(todas_notas_privada) > 1 else 0
    amp_privada = (max(todas_notas_privada) - min(todas_notas_privada)) if todas_notas_privada else 0
    cv_privada = (dp_privada / media_geral_privada * 100) if media_geral_privada else 0

    print("=== RESUMO GERAL ===")
    print(f"Pública -> Média: {media_geral_publica:.2f} | Mediana: {mediana_geral_publica:.2f} | Variância: {var_publica:.2f} | DP: {dp_publica:.2f} | CV: {cv_publica:.2f}% | Amplitude: {amp_publica:.2f}")
    print(f"Privada -> Média: {media_geral_privada:.2f} | Mediana: {mediana_geral_privada:.2f} | Variância: {var_privada:.2f} | DP: {dp_privada:.2f} | CV: {cv_privada:.2f}% | Amplitude: {amp_privada:.2f}")
    print("-" * 80)

    # --- 2. Por Grupo (17 cursos) ---
    print("=== RESULTADOS POR GRUPO ===")
    for codigo_grupo, indice in mapa_grupos.items():
        notas_pub = notas_grupos_publica[indice]
        notas_priv = notas_grupos_privada[indice]

        media_pub = statistics.mean(notas_pub) if notas_pub else 0
        mediana_pub = statistics.median(notas_pub) if notas_pub else 0

        media_priv = statistics.mean(notas_priv) if notas_priv else 0
        mediana_priv = statistics.median(notas_priv) if notas_priv else 0

        if media_pub > media_priv:
            contador_publica_nota_superior += 1
            cursos_publica_superior.append(codigo_grupo)

        media_por_curso_publica[indice] = media_pub
        media_por_curso_privada[indice] = media_priv

        print(
            f"Grupo {codigo_grupo:>3} | "
            f"Pública -> Média: {media_pub:.2f}, Mediana: {mediana_pub:.2f} | "
            f"Privada -> Média: {media_priv:.2f}, Mediana: {mediana_priv:.2f}"
        )

    # --- 3. Resumo da Comparação ---
    print("-" * 80)
    porcentagem = (contador_publica_nota_superior / len(mapa_grupos)) * 100
    print(f"{porcentagem:.2f}% dos grupos em universidade pública tiveram média superior ({contador_publica_nota_superior}/{len(mapa_grupos)}).")
    print("Grupos:", ", ".join(cursos_publica_superior))


leitura_arq1()
leitura_arq3()
processamento()
resultados_com_statistics()