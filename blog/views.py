from django.shortcuts import render


def index(request):
    return render(request, 'blog/index.html')

def posts_list(request):
    posts = [

        {"id": 1, "title": "First Post", "text": "This is first post"},

        {"id": 2, "title": "Second Post", "text": "This is second post"},

        {"id": 3, "title": "Third Post", "text": "This is third post"},

    ]

    return render(request, 'blog/posts.html', {'posts': posts})


from django.http import Http404


def post_detail(request, post_id):
    posts = [
        {"id": 1, "title": "First Post", "text": "This is first post"},
        {"id": 2, "title": "Second Post", "text": "This is second post"},
        {"id": 3, "title": "Third Post", "text": "This is third post"},
    ]

    # Find the post with the matching id
    post = next((p for p in posts if p["id"] == post_id), None)
    if not post:
        raise Http404("Post not found")


    return render(request, 'blog/detail.html', {'post': post})
