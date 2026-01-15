import json

def extract_following(data):
    result = set()
    for item in data.get("relationships_following", []):
        u = item.get("title", "").strip().lower()
        if u:
            result.add(u)
    return result

def extract_followers(data):
    result = set()
    # Instagram format
    if isinstance(data, list):
        for item in data:
            for entry in item.get("string_list_data", []):
                u = entry.get("value", "").strip().lower()
                if u:
                    result.add(u)
    # Threads format
    if "text_post_app_text_post_app_followers" in data:
        for item in data["text_post_app_text_post_app_followers"]:
            for entry in item.get("string_list_data", []):
                u = entry.get("value", "").strip().lower()
                if u:
                    result.add(u)
    return result

with open("following.json") as f:
    following_data = json.load(f)

with open("followers.json") as f:
    followers_data = json.load(f)

following = extract_following(following_data)
followers = extract_followers(followers_data)

not_following_back = sorted(following - followers)

with open("not_following_back.txt", "w") as f:
    f.write("\n".join(not_following_back))

print("Following:", len(following))
print("Followers:", len(followers))
print("Not following back:", len(not_following_back))
