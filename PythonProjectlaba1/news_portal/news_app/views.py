import json
import os
from django.shortcuts import render, redirect
from django.http import Http404
from datetime import date
from .forms import NewsForm

# --- Вспомогательные функции (раньше были в utils.py) ---
def get_json_path():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, 'data')
    os.makedirs(data_dir, exist_ok=True)
    return os.path.join(data_dir, 'news.json')

def load_news():
    path = get_json_path()
    if not os.path.exists(path):
        return []
    with open(path, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except:
            return []

def save_news(news_list):
    path = get_json_path()
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(news_list, f, ensure_ascii=False, indent=2)

def get_next_id():
    news = load_news()
    return max((n['id'] for n in news), default=0) + 1
# --- Конец вспомогательных функций ---

def home_view(request):
    print("home_view вызван!")
    news_list = load_news()
    news_list.sort(key=lambda x: x['date'], reverse=True)
    return render(request, 'home.html', {
        'news_list': news_list,
        'today': date.today().isoformat(),
    })

def news_detail_view(request, news_id):
    news_list = load_news()
    news_item = next((n for n in news_list if n['id'] == news_id), None)
    if not news_item:
        raise Http404("Новость не найдена")
    return render(request, 'news_detail.html', {'news': news_item})

def add_news_view(request):
    if request.method == 'POST':
        form = NewsForm(request.POST)
        if form.is_valid():
            new_id = get_next_id()
            new_news = {
                'id': new_id,
                'title': form.cleaned_data['title'],
                'summary': form.cleaned_data['summary'],
                'content': form.cleaned_data['content'],
                'date': date.today().isoformat(),
            }
            news_list = load_news()
            news_list.append(new_news)
            save_news(news_list)
            return redirect('success')
    else:
        form = NewsForm()
    return render(request, 'add_news.html', {'form': form})

def success_view(request):
    return render(request, 'success.html')