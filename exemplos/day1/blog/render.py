from database import conn 
from pathlib import Path


# 1 - obter os passos

cursor = conn.cursor()
fields = ["id", "title", "content", "author"]
results = cursor.execute("SELECT * FROM posts;")
posts = [dict(zip(fields, post)) for post in results]
# print(posts)

# 2 - criar um arquivo HTML para cada post
site_dir = Path("site")
site_dir.mkdir(exist_ok=True)

# 3 - Criar um arquivo HTML para cada post
def get_post_url(post):
    slug = post["title"].lower().replace(" ", "-")
    return f"{slug}.html"

# 4 - Renderizar o conteúdo de cada post em um arquivo HTML

index_template = Path("list.template.html").read_text()
index_page = site_dir / Path("index.html")

post_list = [
    f"<li> <a href= '{get_post_url(post)}' > {post['title']} </a> </li> "
    for post in posts
]

index_page.write_text(
    index_template.format(post_list="\n".join(post_list))
)

# 5 - Renderizar o conteúdo de cada post em um arquivo HTML
post_template = Path("post.template.html").read_text()
for post in posts:
    post_page = site_dir / Path(get_post_url(post))
    post_page.write_text(post_template.format(post=post))

print("Site gerado com sucesso!")

conn.close()