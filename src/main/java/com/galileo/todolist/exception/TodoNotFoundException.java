package com.galileo.todolist.exception;

public class TodoNotFoundException extends RuntimeException {

    public TodoNotFoundException(Long id) {
        super("No existe una tarea con id " + id);
    }
}
