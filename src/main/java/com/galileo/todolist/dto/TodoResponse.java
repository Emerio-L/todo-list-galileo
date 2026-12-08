package com.galileo.todolist.dto;

import com.galileo.todolist.model.TodoStatus;
import com.galileo.todolist.model.TodoType;
import java.time.LocalDate;
import java.time.OffsetDateTime;

public record TodoResponse(
        Long id,
        String title,
        String description,
        TodoStatus status,
        TodoType type,
        LocalDate dueDate,
        OffsetDateTime createdAt,
        OffsetDateTime updatedAt
) {
}
