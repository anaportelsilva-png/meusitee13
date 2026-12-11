import streamlit as st

# Configurações iniciais da página
st.set_page_config(
    page_title="Portfólio - Ana Portel",
    page_icon="💻",
    layout="centered"
)

# 1. Página inicial e apresentação pessoal
st.title("💻 Portfólio Pessoal - Ana Portel")
st.subheader("Bem-vindo(a) ao meu portfólio!")

st.write("""
Olá! Seja bem-vindo(a) ao meu espaço pessoal!
Aqui você poderá conhecer um pouco sobre mim,
minha formação, minhas habilidades e meus interesses.
""")

st.header("Sobre mim")

st.write("""
Meu nome é Ana Portel.
Sou estudante do curso técnico em Informática.
Gosto de aprender coisas novas e conhecer diferentes áreas.
Tenho interesse por tecnologia e programação.
Também gosto de atividades criativas e esportivas.
Este portfólio apresenta um pouco da minha trajetória e personalidade.
""")

st.image(
    "https://images.unsplash.com/photo-1518770660439-4636190af475",
    caption="Tecnologia e inovação",
    use_container_width=True
)

st.divider()

# 2. Informações acadêmicas
st.header("🎓 Minha formação")

st.write("*Curso:* Informática")
st.write("*Instituição:* IFMS")
st.write("*Semestre:* 6º semestre")

st.subheader("Minhas disciplinas favoritas")

st.write("""
- Biologia
- História
- Inglês
""")

st.divider()

# 3. Habilidades e interesses
st.header("⭐ Minhas habilidades")

st.write("""
- Cozinhar
- Dançar
- Jogar vôlei
""")

st.subheader("Meus hobbies favoritos")

st.write("""
- Gravar vídeos
- Me maquiar
- Pintar
""")

st.subheader("Área profissional de interesse")

st.write("""
Tenho interesse em trabalhar na área de Programação.
Gostaria de desenvolver sistemas, criar projetos
e aprender novas tecnologias.
""")

st.divider()

# 4. Formulário interativo
st.header("📝 Conheça o visitante")

nome = st.text_input("Qual é o seu nome?")

idade = st.number_input(
    "Qual é a sua idade?",
    min_value=0,
    max_value=120,
    value=18
)

curso = st.selectbox(
    "Qual curso você tem interesse?",
    ["Informática", "Administração", "Mecânica", "Outro"]
)

mensagem = st.text_area("Deixe uma mensagem:")

if st.button("Exibir informações"):
    if nome.strip() == "" or idade == 0:
        st.warning("Preencha seu nome e sua idade!")
    else:
        st.success("Informações enviadas com sucesso!")

        st.write("*Nome:*", nome)
        st.write("*Idade:*", idade)
        st.write("*Curso escolhido:*", curso)
        st.write("*Mensagem:*", mensagem)

        if idade >= 18:
            st.write("O visitante é maior de idade.")
        else:
            st.write("O visitante é menor de idade.")

st.divider()

# 5. Calculadora interativa
st.header("🧮 Calculadora")

numero1 = st.number_input("Digite o primeiro número:", key="num1")

numero2 = st.number_input("Digite o segundo número:", key="num2")

operacao = st.selectbox(
    "Escolha a operação:",
    ["Adição", "Subtração", "Multiplicação", "Divisão"]
)

if st.button("Calcular"):

    if operacao == "Adição":
        resultado = numero1 + numero2

    elif operacao == "Subtração":
        resultado = numero1 - numero2

    elif operacao == "Multiplicação":
        resultado = numero1 * numero2

    elif operacao == "Divisão":
        if numero2 != 0:
            resultado = numero1 / numero2
        else:
            st.error("Não é possível dividir por zero!")
            resultado = None

    if resultado is not None:
        st.success(f"O resultado é: {resultado}")

st.divider()

# Mensagem final
st.write("💻 Obrigada por visitar meu portfólio!")
st.caption("Desenvolvido por Ana Portel - IFMS")