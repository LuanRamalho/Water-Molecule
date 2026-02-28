import py3Dmol

# Definindo a estrutura da molécula (XYZ format)
xyz_data = """3
water
O  0.000  0.000  0.000
H  0.958  0.000  0.000
H -0.239  0.927  0.000"""

# Criando a visualização
view = py3Dmol.view(width=400, height=300)
view.addModel(xyz_data, "xyz")
view.setStyle({'stick': {}})
view.zoomTo()

# Gerando o conteúdo HTML
# O método ._make_html() extrai o código necessário para o arquivo
html_content = view._make_html()

# Salvando em um arquivo .html
with open("molecula_agua.html", "w") as f:
    f.write(html_content)

print("Arquivo 'molecula_agua.html' gerado com sucesso!")