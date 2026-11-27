import pandas as pd

def movie_rating(movies: pd.DataFrame, users: pd.DataFrame, movie_rating: pd.DataFrame) -> pd.DataFrame:
    usuario_mais_avaliacoes=pd.merge(movie_rating, users, on = 'user_id', how='inner')
    usuario_mais_avaliacoes=usuario_mais_avaliacoes.groupby(['user_id','name'], as_index=False)['rating'].count()
    usuario_mais_avaliacoes=usuario_mais_avaliacoes.sort_values(by=['rating', 'name'], ascending=[False, True]).head(1)[['name']].rename(columns={'name': 'results'})

    filme_maior_classificacao=pd.merge(movie_rating, movies, on = 'movie_id', how='inner')
    filme_maior_classificacao=filme_maior_classificacao[(filme_maior_classificacao['created_at'] >= '2020-02-01') & 
    (filme_maior_classificacao['created_at'] < '2020-03-01')]
    filme_maior_classificacao=filme_maior_classificacao.groupby(['movie_id', 'title'], as_index=False)['rating'].mean()
    filme_maior_classificacao=filme_maior_classificacao.sort_values(by=['rating', 'title'], ascending=[False, True]).head(1)[['title']].rename(columns={'title': 'results'})
    
    return pd.concat([usuario_mais_avaliacoes, filme_maior_classificacao], ignore_index=True)





    