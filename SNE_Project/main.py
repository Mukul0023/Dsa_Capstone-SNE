from profiles import ProfileManager
from graph_network import SocialGraph
from bfs_search import bfs_shortest_path
from dfs_search import dfs_depth
from recommendation import recommend_users

pm = ProfileManager()
sg = SocialGraph()

# Add Users
pm.add_user("u1", "Nitin", 21, "Delhi",
            ["coding", "music", "gaming"])

pm.add_user("u2", "Aman", 22, "Mumbai",
            ["gaming", "sports", "music"])

pm.add_user("u3", "Riya", 20, "Pune",
            ["reading", "music", "art"])

pm.add_user("u4", "Karan", 23, "Delhi",
            ["coding", "AI", "gaming"])

pm.add_user("u5", "Simran", 21, "Chandigarh",
            ["art", "travel", "music"])

pm.add_user("u6", "Rahul", 24, "Jaipur",
            ["coding", "sports", "AI"])

# Add graph users
for uid in pm.users:
    sg.add_user(uid)

# Add Friendships
sg.add_friendship("u1", "u2")
sg.add_friendship("u1", "u3")
sg.add_friendship("u2", "u4")
sg.add_friendship("u3", "u5")
sg.add_friendship("u4", "u6")
sg.add_friendship("u5", "u6")
sg.add_friendship("u2", "u5")
sg.add_friendship("u1", "u6")

# Remove friendship
sg.remove_friendship("u1", "u6")

# Show Profiles
print(pm.get_profile("u1"))
print(pm.get_profile("u2"))
print(pm.get_profile("u3"))

# Update Profiles
pm.update_profile("u1", "city", "Gurgaon")
pm.update_profile("u2", "age", 23)

# BFS Queries
print("\nShortest Path:")
print(bfs_shortest_path(sg.graph, "u1", "u6"))
print(bfs_shortest_path(sg.graph, "u3", "u4"))

# DFS Exploration
print("\nDFS Depth 2:")
print(dfs_depth(sg.graph, "u1", 2))

print("\nDFS Depth 3:")
print(dfs_depth(sg.graph, "u1", 3))

# Recommendations
print("\nRecommendations for u1:")
print(recommend_users(pm.users, sg.graph, "u1"))