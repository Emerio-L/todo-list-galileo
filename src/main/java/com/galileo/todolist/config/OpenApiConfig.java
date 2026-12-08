package com.galileo.todolist.config;

import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Contact;
import io.swagger.v3.oas.models.info.Info;
import io.swagger.v3.oas.models.info.License;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class OpenApiConfig {

    @Bean
    public OpenAPI todoListOpenApi() {
        return new OpenAPI()
                .info(new Info()
                        .title("Todo List API")
                        .version("2.0.0")
                        .description("API REST para administrar tareas usando Spring Boot y H2 en memoria.")
                        .contact(new Contact().name("Galileo").email("soporte@example.com"))
                        .license(new License().name("MIT")));
    }
}

