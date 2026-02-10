import json

with open('resource/library.json', 'r', encoding='utf-8') as f:
    books = json.load(f)

print("Все книги в библиотеке:")
for book in books:
    print(f"ID {book['id']}: {book['title']} ({book['author']}, {book['year']}), {book['available']}")

search_author = "Достоевский"
print(f"\nПоиск книг автора '{search_author}':")
for book in books:
    if search_author in book['author']:
        print(f"ID {book['id']}: {book['title']} ({book['author']}, {book['year']}), {book['available']}")

search_title = "Мастер и Маргарита"
print(f"\nПоиск книг названия '{search_title}':")
for book in books:
    if search_title in book['title']:
        print(f"ID {book['id']}: {book['title']} ({book['author']}, {book['year']}), {book['available']}")

print("\nДобавление новой книги")
new_id = max(book['id'] for book in books) + 1
new_book = {
    "id": new_id,
    "title": "Сила",
    "author": "Серцевик",
    "year": 3545,
    "available": True
}
books.append(new_book)
print(f"Книга '{new_book['title']}' добавлена с ID {new_id}.")

book_id_to_change = 3
for book in books:
    if book['id'] == book_id_to_change:
        book['available'] = False
        print(f"\nКнига '{book['title']}' выдана.")
        break

book_id_to_delete = 2
for i in range(len(books)):
    if books[i]['id'] == book_id_to_delete:
        deleted_title = books[i]['title']
        books.pop(i)
        print(f"\nКнига '{deleted_title}' удалена.")
        break

with open('resource/library.json', 'w', encoding='utf-8') as f:
    json.dump(books, f, ensure_ascii=False, indent=2)

available_books = [b for b in books if b['available']]
with open('resource/available_books.txt', 'w', encoding='utf-8') as f:
    for book in available_books:
        f.write(f"ID {book['id']}: {book['title']}\n")
        f.write(f"   Автор: {book['author']}, год: {book['year']}\n\n")