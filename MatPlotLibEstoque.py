import matplotlib.pyplot as plt #Biblioteca Matplotlib utilizada para criar visualizações gráficas de dados, como gráficos de linha, barras, pizza e dispersão

#Listas representando os dias da semana e o estoque de um produto específico"
dias = [1, 2, 3, 4, 5, 6, 7] #Dias da semana (1 a 7)
estoque = [100, 95, 110, 105, 120, 115, 130] #Quantidade de estoque correspondente a cada dia

#Criação do gráfico de linha para representar a tendência de estoque diário
plt.plot(dias, estoque, label="Estoque", color="red") #Desenha a linha em vermelho com o rótulo “Estoque”
plt.xlabel("Dias") #Define o nome do eixo X
plt.ylabel("Estoque") #Define o nome do eixo Y
plt.legend() #Exibe a legenda do gráfico
plt.show() #Mostra o gráfico na tela

#Listas representando diferentes produtos e suas quantidades em estoque
produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam'] #Nomes dos produtos
qntds = [50, 75, 30, 60] #Quantidades em estoque correspondentes aos produtos

#Criação do gráfico de barras para exibir o estoque de cada produto
plt.bar(produtos, qntds, color="cyan") #Desenha as barras na cor ciano para cada produto
plt.xlabel("Produtos") #Define o nome do eixo X
plt.ylabel("Quantidade em estoque") #Define o nome do eixo Y
plt.legend() #Exibe a legenda do gráfico
plt.show() #Mostra o gráfico na tela

#Listas representando categorias e valores de vendas totais
categoria = ['Eletrônicos', 'Vestuário', 'Alimentos'] #Categorias de produtos
valores = [15000, 8000, 5000] #Valores de vendas correspondentes a cada categoria
cores = ['red', 'blue', 'green'] #Cores definidas para cada fatia do gráfico de pizza

#Criação do gráfico de pizza para representar a proporção de vendas por categoria
fig, ax = plt.subplots() #Cria a figura e o eixo onde o gráfico será desenhado
ax.pie(valores, labels=categoria, colors=cores) #Desenha o gráfico de pizza com rótulos e cores personalizadas
plt.show() #Exibe o gráfico de pizza na tela

#Listas representando preços de mercadorias e suas quantidades em estoque
preços = [50, 120, 300, 80, 20] #Preços individuais de diferentes mercadorias
estoque2 = [80, 25, 10, 70, 150] #Quantidades disponíveis em estoque correspondentes aos preços

#Criação do gráfico de dispersão para analisar a relação entre preço e quantidade em estoque
plt.scatter(preços, estoque2) #Desenha os pontos de dispersão com base em preços e quantidades
plt.xlabel("Preço da mercadoria") #Define o nome do eixo X
plt.ylabel("Quantidade em estoque") #Define o nome do eixo Y
plt.show() #Exibe o gráfico de dispersão na tela
