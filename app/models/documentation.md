# Education AI Models Documentation

## Overview
This documentation provides a detailed explanation of the models used in the Education AI application. The models handle user management, chat interactions, vector storage, conversations, and messages.

## Models

### 1. UserModel (`models.py`)
Handles user-related database operations and authentication.

#### Key Functions:

```python
def create_user(username, useremail, password, class_standard, medium, groq_api_key)
```
Creates a new user in the database with provided credentials and settings.
- Input: User details including username, email, password, class standard, medium, and API key
- Output: Returns the new user's ID
- Summary: Creates a new user record in the database with validation for unique email/username

```python
def get_user_by_email(useremail)
```
Retrieves user details using their email address.
- Input: User's email address
- Output: Dictionary containing user details or None if not found
- Summary: Fetches user information from database using email as the lookup key

```python
def update_api_key(new_api_key)
```
Updates the user's Groq API key.
- Input: New API key string
- Output: Boolean indicating success
- Summary: Updates the user's API key in the database with validation

### 2. ChatModel (`models.py`)
Manages chat interactions with the AI model, including rate limiting and error handling.

#### Key Functions:

```python
def generate_response(input_text, system_prompt, chat_history)
```
Generates AI responses to user input with rate limiting and error handling.
- Input: User input text, optional system prompt, and chat history
- Output: Generated response text
- Summary: Processes user input through the AI model with proper rate limiting and error handling

```python
def get_token_usage()
```
Retrieves current token usage statistics.
- Input: None
- Output: Dictionary containing token usage information
- Summary: Returns current token usage metrics for monitoring and rate limiting

### 3. VectorStoreModel (`models.py`)
Manages vector storage for document embeddings and similarity search.

#### Key Functions:

```python
def create_vectorstore(documents)
```
Creates a vector store from provided documents.
- Input: List of documents to process
- Output: None
- Summary: Processes documents and creates vector embeddings for similarity search

```python
def search_similar(query, k=3)
```
Searches for similar documents to the query.
- Input: Search query and number of results (k)
- Output: List of similar documents
- Summary: Performs similarity search using vector embeddings

### 4. ConversationModel (`conversation.py`)
Handles conversation management and message storage.

#### Key Functions:

```python
def create_conversation(title)
```
Creates a new conversation.
- Input: Conversation title
- Output: New conversation ID
- Summary: Creates a new conversation record in the database

```python
def get_conversations(limit=4)
```
Retrieves recent conversations.
- Input: Maximum number of conversations to retrieve
- Output: List of conversation dictionaries
- Summary: Fetches user's recent conversations with pagination

```python
def save_message(conversation_id, message, role)
```
Saves a message to a conversation.
- Input: Conversation ID, message content, and role (user/assistant)
- Output: Message ID
- Summary: Stores a new message in the database with conversation association

### 5. Message Model (`message.py`)
Handles individual message operations.

#### Key Functions:

```python
def save(content, role)
```
Saves a single message.
- Input: Message content and role
- Output: Message ID
- Summary: Stores a new message in the database

```python
def get_messages(conversation_id)
```
Retrieves all messages for a conversation.
- Input: Conversation ID
- Output: List of message dictionaries
- Summary: Fetches all messages associated with a conversation

## Rate Limiting and Error Handling

The application implements sophisticated rate limiting and error handling through the `TokenBucket` class:

```python
class TokenBucket
```
Manages API rate limiting with token bucket algorithm.
- Features:
  - Configurable rate and capacity
  - Error tracking and recovery
  - Daily limit handling
  - Request history tracking
- Summary: Implements token bucket algorithm for rate limiting with error recovery and monitoring

## Database Schema

The models interact with the following main database tables:
1. `users` - Stores user information and credentials
2. `conversations` - Stores conversation metadata
3. `messages` - Stores individual messages
4. `survey_responses` - Stores user feedback

## Error Handling

All models implement comprehensive error handling with:
- Detailed error logging
- Database transaction management
- Rate limit handling
- API error recovery
- User-friendly error messages

## Best Practices

1. Always use the provided database connection through `get_db()`
2. Implement proper error handling and logging
3. Use type hints for better code maintainability
4. Follow the rate limiting guidelines
5. Handle API errors gracefully
6. Use transactions for database operations 