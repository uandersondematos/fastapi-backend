# 1 -  conectar com o banco de dados

from sqlite3 import connect

conn = connect("blog.db")
cursor = conn.cursor()

# 2 - definir e criar a tabela para salvar os posts
cursor.execute(
    """\
    CREATE TABLE if not exists posts (
        id integer PRIMARY KEY AUTOINCREMENT,
        title varchar UNIQUE NOT NULL,
        content varchar NOT NULL,
        author varchar NOT NULL
    );
    """
)


#print("""\
#      Tabela criada com sucesso!"
#      Agurdando a inserção dos posts iniciais...
#      
#      """
#      )

# 3 - Inserir posts iniciais na tabela

posts = [
    {
        "title": "Python é eleita a primeira linguagem de programação do mundo",
        "content": """\
        A linguagem de programação Python foi eleita a primeira linguagem de programação do mundo,
        de acordo com o índice TIOBE, que classifica as linguagens de programação mais populares 
        com base em uma variedade de fatores, incluindo o número de engenheiros qualificados em todo o mundo, 
        cursos e fornecedores de terceiros. Python é uma linguagem de programação de alto nível, 
        interpretada.
        """,
        "author": "Uanderson Costa Sampaio de Matos",
    },
    {
        "title": "Python é a linguagem de programação mais popular do mundo",
        "content": """\
        Python é a linguagem de programação mais popular do mundo, de acordo com o índice TIOBE, 
        que classifica as linguagens de programação mais populares com base em uma variedade de fatores,
        incluindo o número de engenheiros qualificados em todo o mundo, cursos e fornecedores de terceiros. 
        Python. é uma linguagem de programação de alto nível, interpretada.
        """,
        "author": "Guido van Rossum",
    }
]
# 4 - Inserir os posts iniciais na tabela, caso ela esteja vazia

count = cursor.execute("SELECT * FROM posts;").fetchall()
if not count:
    cursor.executemany(
        """\
        INSERT INTO posts (title, content, author) 
        VALUES (:title, :content, :author);
        """,
        posts,
    )

conn.commit()


# 5 - VErificamos os posts inseridos
posts =cursor.execute("SELECT * FROM posts;").fetchall()
asserts = len(posts) >= 2

#print("Posts inseridos com sucesso")


# conn.close()