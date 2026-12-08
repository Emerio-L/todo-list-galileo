package com.galileo.todolist.repository;

import com.galileo.todolist.model.Todo;
import com.galileo.todolist.model.TodoStatus;
import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

public interface TodoRepository extends JpaRepository<Todo, Long> {

    List<Todo> findByStatus(TodoStatus status);
}
