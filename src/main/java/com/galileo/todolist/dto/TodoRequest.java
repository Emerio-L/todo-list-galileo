package com.galileo.todolist.dto;

import com.galileo.todolist.model.TodoStatus;
import com.galileo.todolist.model.TodoType;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import java.time.LocalDate;

public record TodoRequest(
        @NotBlank(message = "El titulo es obligatorio")
        @Size(max = 120, message = "El titulo no puede exceder 120 caracteres")
        String title,

        @NotBlank(message = "La descripcion es obligatoria")
        @Size(max = 500, message = "La descripcion no puede exceder 500 caracteres")
        String description,

        TodoStatus status,

        @jakarta.validation.constraints.NotNull(message = "El tipo es obligatorio")
        TodoType type,

        LocalDate dueDate
) {
}
