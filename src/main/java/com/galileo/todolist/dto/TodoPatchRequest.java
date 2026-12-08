package com.galileo.todolist.dto;

import com.galileo.todolist.model.TodoStatus;
import com.galileo.todolist.model.TodoType;
import jakarta.validation.constraints.Size;
import java.time.LocalDate;

public record TodoPatchRequest(
        @Size(max = 120, message = "El titulo no puede exceder 120 caracteres")
        String title,

        @Size(max = 500, message = "La descripcion no puede exceder 500 caracteres")
        String description,

        TodoStatus status,

        TodoType type,

        LocalDate dueDate
) {
}
