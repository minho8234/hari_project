from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from .models import FeedPost, FeedComment

TAGS = ['패션','일상','테크','여행','뷰티','음악','맛집','운동']
EMOJIS = ['📸','👗','☕','🤖','🌸','💄','🎵','🍣','💻','✈️','💪','🎨']

@login_required
def feed_list(request):
    tag = request.GET.get('tag', '')
    posts = FeedPost.objects.filter(is_published=True)
    if tag:
        posts = posts.filter(tag=tag)
    return render(request, 'feed/list.html', {'posts': posts, 'tags': TAGS, 'active_tag': tag})

@login_required
def feed_detail(request, pk):
    post = get_object_or_404(FeedPost, pk=pk)
    comments = post.comments.select_related('user').all()
    if request.method == 'POST':
        content = request.POST.get('content', '').strip()
        if content:
            FeedComment.objects.create(post=post, user=request.user, content=content)
            request.user.points += 2
            request.user.save(update_fields=['points'])
            return redirect('feed:detail', pk=pk)
    return render(request, 'feed/detail.html', {'post': post, 'comments': comments})

@login_required
@require_POST
def like_post(request, pk):
    post = get_object_or_404(FeedPost, pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        liked = False
    else:
        post.likes.add(request.user)
        liked = True
        request.user.points += 2
        request.user.save(update_fields=['points'])
    return JsonResponse({'liked': liked, 'count': post.like_count()})

@login_required
def feed_upload(request):
    if not request.user.is_staff:
        return redirect('feed:list')
    if request.method == 'POST':
        caption = request.POST.get('caption', '').strip()
        tag = request.POST.get('tag', '일상')
        emoji = request.POST.get('emoji', '📸')
        image = request.FILES.get('image')
        if caption:
            FeedPost.objects.create(
                title=caption[:50],
                caption=caption,
                tag=tag,
                emoji=emoji,
                image=image,
                is_published=True,
            )
            messages.success(request, '피드가 업로드됐어요! ✨')
            return redirect('feed:list')
    return render(request, 'feed/upload.html', {'tags': TAGS, 'emojis': EMOJIS})
