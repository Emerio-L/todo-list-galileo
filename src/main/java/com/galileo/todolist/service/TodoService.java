package com.galileo.todolist.service;

import com.galileo.todolist.dto.TodoPatchRequest;
import com.galileo.todolist.dto.TodoRequest;
import com.galileo.todolist.dto.TodoResponse;
import com.galileo.todolist.exception.TodoNotFoundException;
import com.galileo.todolist.model.Todo;
import com.galileo.todolist.model.TodoStatus;
import com.galileo.todolist.model.TodoType;
import com.galileo.todolist.repository.TodoRepository;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class TodoService {

    private final TodoRepository todoRepository;

    public TodoService(TodoRepository todoRepository) {
        this.todoRepository = todoRepository;
    }

    @Transactional(readOnly = true)
    public List<TodoResponse> findAll(TodoStatus status) {
        List<Todo> todos = status == null
                ? todoRepository.findAll()
                : todoRepository.findByStatus(status);
        return todos.stream().map(this::toResponse).toList();
    }

    @Transactional(readOnly = true)
    public TodoResponse findById(Long id) {
        return toResponse(getTodo(id));
    }

    @Transactional
    public TodoResponse create(TodoRequest request) {
        Todo todo = new Todo();
        applyRequest(todo, request);
        return toResponse(todoRepository.save(todo));
    }

    @Transactional
    public TodoResponse update(Long id, TodoRequest request) {
        Todo todo = getTodo(id);
        applyRequest(todo, request);
        return toResponse(todoRepository.save(todo));
    }

    @Transactional
    public TodoResponse patch(Long id, TodoPatchRequest request) {
        Todo todo = getTodo(id);
        if (request.title() != null) {
            todo.setTitle(request.title());
        }
        if (request.description() != null) {
            todo.setDescription(request.description());
        }
        if (request.status() != null) {
            todo.setStatus(request.status());
        }
        if (request.type() != null) {
            todo.setType(request.type());
        }
        if (request.dueDate() != null) {
            todo.setDueDate(request.dueDate());
        }
        return toResponse(todoRepository.save(todo));
    }

    @Transactional
    public TodoResponse markCompleted(Long id) {
        Todo todo = getTodo(id);
        todo.setStatus(TodoStatus.COMPLETED);
        return toResponse(todoRepository.save(todo));
    }

    @Transactional
    public void delete(Long id) {
        Todo todo = getTodo(id);
        todoRepository.delete(todo);
    }

    private Todo getTodo(Long id) {
        return todoRepository.findById(id).orElseThrow(() -> new TodoNotFoundException(id));
    }

    private void applyRequest(Todo todo, TodoRequest request) {
        todo.setTitle(request.title());
        todo.setDescription(request.description());
        todo.setStatus(request.status() == null ? TodoStatus.PENDING : request.status());
        todo.setType(request.type());
        todo.setDueDate(request.dueDate());
    }

    private TodoResponse toResponse(Todo todo) {
        return new TodoResponse(
                todo.getId(),
                todo.getTitle(),
                todo.getDescription(),
                todo.getStatus(),
                todo.getType(),
                todo.getDueDate(),
                todo.getCreatedAt(),
                todo.getUpdatedAt()
        );
    }
}
