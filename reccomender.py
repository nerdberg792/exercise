import math


USERS = {
    "Alice": {"Inception": 5, "Interstellar": 4, "Matrix": 5},
    "Bob":   {"Inception": 4, "Matrix": 4, "Avatar": 3},
    "Carol": {"Interstellar": 5, "Avatar": 4},
    "Dave":  {"Inception": 5, "Interstellar": 3, "Avatar": 4}
}

def cosine_similarity(u1  , u2):
    common = set(u1) & set(u2)
    if not common:
        return 0 
    dot = sum(u1[i]*u2[i] for i in common)
    mag1 = math.sqrt(sum(u1[i]**2 for i in u1))
    mag2 = math.sqrt(sum(u2[i]**2 for i in u2))

    return dot / (mag1 * mag2)

def get_similar_users(target , users    , top_k = 2 ):
    scores = [] 
    for user , ratings in users.items():
        if user == target:
            continue 
        sim = cosine_similarity(target , ratings )
        scores.append((user , sim))
    return sorted(scores , key = lambda x: x[1] , reverse = True)[:top_k]
    
def reccomend(target , users ) :
    if target not in users:
        return "User not found"
    similar_users = get_similar_users(target , users)
    recommendations = []
    for user , sim in similar_users:
        for movie in users[user]:
            if movie not in users[target]:
                recommendations.append((movie , users[user][movie]))
    return recommendations

print(reccomend("Alice" , USERS))
    