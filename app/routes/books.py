from flask import Blueprint, jsonify, request

books_bp = Blueprint('books', __name__, url_prefix='/api/v1/books')

@books_bp.route('/', methods=['GET'])
def get_all_books():
    from app.services.book_service import get_all_books
    books = get_all_books()
    return jsonify(books), 200
    
@books_bp.route('/', methods=['POST'])
def post_book():
    from app.services.book_service import create_book
    book_data = request.get_json()
    new_book = create_book(book_data)
    return jsonify(new_book), 201

@books_bp.route('/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    from app.services.book_service import delete_book
    success = delete_book(book_id)
    if success:
        return jsonify({"message": "Book deleted successfully"}), 200
    else:
        return jsonify({"error": "Book not found"}), 404