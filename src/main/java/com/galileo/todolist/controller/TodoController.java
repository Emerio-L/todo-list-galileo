package com.galileo.todolist.controller;

import com.galileo.todolist.dto.ApiErrorResponse;
import com.galileo.todolist.dto.TodoPatchRequest;
import com.galileo.todolist.dto.TodoRequest;
import com.galileo.todolist.dto.TodoResponse;
import com.galileo.todolist.model.TodoStatus;
import com.galileo.todolist.service.TodoService;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import java.net.URI;
import java.util.List;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PatchMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/v1/todos")
@Tag(name = "Todos", description = "Operaciones para administrar tareas")
public class TodoController {

    private final TodoService todoService;

    public TodoController(TodoService todoService) {
        this.todoService = todoService;
    }

    @GetMapping
    @Operation(summary = "Listar tareas", description = "Obtiene todas las tareas o filtra por estado.")
    public ResponseEntity<List<TodoResponse>> findAll(
            @Parameter(description = "Estado opcional: PENDING, IN_PROGRESS o COMPLETED")
            @RequestParam(required = false) TodoStatus status
    ) {
        return ResponseEntity.ok(todoService.findAll(status));
    }

    @GetMapping("/{id}")
    @Operation(summary = "Buscar tarea por id")
    @ApiResponse(responseCode = "404", description = "Tarea no encontrada",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<TodoResponse> findById(@PathVariable Long id) {
        return ResponseEntity.ok(todoService.findById(id));
    }

    @PostMapping
    @Operation(summary = "Crear tarea")
    @ApiResponse(responseCode = "201", description = "Tarea creada")
    @ApiResponse(responseCode = "400", description = "Solicitud invalida",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<TodoResponse> create(@Valid @RequestBody TodoRequest request) {
        TodoResponse response = todoService.create(request);
        return ResponseEntity.created(URI.create("/api/v1/todos/" + response.id())).body(response);
    }

    @PutMapping("/{id}")
    @Operation(summary = "Actualizar tarea completa")
    @ApiResponse(responseCode = "404", description = "Tarea no encontrada",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<TodoResponse> update(@PathVariable Long id, @Valid @RequestBody TodoRequest request) {
        return ResponseEntity.ok(todoService.update(id, request));
    }

    @PatchMapping("/{id}")
    @Operation(summary = "Actualizar parcialmente una tarea")
    @ApiResponse(responseCode = "404", description = "Tarea no encontrada",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<TodoResponse> patch(@PathVariable Long id, @Valid @RequestBody TodoPatchRequest request) {
        return ResponseEntity.ok(todoService.patch(id, request));
    }

    @PatchMapping("/{id}/complete")
    @Operation(summary = "Marcar tarea como completada")
    @ApiResponse(responseCode = "404", description = "Tarea no encontrada",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<TodoResponse> markCompleted(@PathVariable Long id) {
        return ResponseEntity.ok(todoService.markCompleted(id));
    }

    @DeleteMapping("/{id}")
    @Operation(summary = "Eliminar tarea")
    @ApiResponse(responseCode = "204", description = "Tarea eliminada")
    @ApiResponse(responseCode = "404", description = "Tarea no encontrada",
            content = @Content(schema = @Schema(implementation = ApiErrorResponse.class)))
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        todoService.delete(id);
        return ResponseEntity.noContent().build();
    }
}
