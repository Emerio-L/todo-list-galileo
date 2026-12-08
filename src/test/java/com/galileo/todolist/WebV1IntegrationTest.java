package com.galileo.todolist;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.AutoConfigureMockMvc;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.*;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.*;
import static org.hamcrest.Matchers.containsString;

@SpringBootTest(properties = "spring.datasource.url=jdbc:h2:mem:v1checks;DB_CLOSE_DELAY=-1")
@AutoConfigureMockMvc
class WebV1IntegrationTest {
    @Autowired MockMvc mvc;
    @Autowired ObjectMapper json;

    @Test
    void servesWebAndDocumentation() throws Exception {
        mvc.perform(get("/index.html")).andExpect(status().isOk())
            .andExpect(content().string(containsString("TodoList v2.0")))
            .andExpect(content().string(containsString("Filtrar estado")))
            .andExpect(content().string(containsString("Buscar")))
            .andExpect(content().string(containsString("Tipo")))
            .andExpect(content().string(containsString("count-completed")));
        mvc.perform(get("/app.js")).andExpect(status().isOk());
        mvc.perform(get("/styles.css")).andExpect(status().isOk());
        mvc.perform(get("/actuator/health")).andExpect(status().isOk())
            .andExpect(jsonPath("$.status").value("UP"));
        mvc.perform(get("/swagger-ui.html")).andExpect(status().is3xxRedirection());
    }

    @Test
    void updatesAllFieldsAndPreservesCreationDate() throws Exception {
        var result = mvc.perform(post("/api/v1/todos").contentType(MediaType.APPLICATION_JSON)
                .content("""
                {"title":"Inicial","description":"Detalle","status":"PENDING","type":"HOME","dueDate":"2027-01-01"}
                """)).andExpect(status().isCreated()).andReturn();
        var original = json.readTree(result.getResponse().getContentAsString());
        String path = "/api/v1/todos/" + original.get("id").asLong();
        var persisted = json.readTree(mvc.perform(get(path)).andReturn().getResponse().getContentAsString());
        try {
            mvc.perform(put(path).contentType(MediaType.APPLICATION_JSON).content("""
                {"title":"Actualizada","description":"Nuevo detalle","status":"IN_PROGRESS","type":"HOME","dueDate":null}
                """)).andExpect(status().isOk())
                .andExpect(jsonPath("$.title").value("Actualizada"))
                .andExpect(jsonPath("$.description").value("Nuevo detalle"))
                .andExpect(jsonPath("$.status").value("IN_PROGRESS"))
                .andExpect(jsonPath("$.type").value("HOME"))
                .andExpect(jsonPath("$.createdAt").value(persisted.get("createdAt").asText()))
                .andExpect(jsonPath("$.dueDate").isEmpty());
            mvc.perform(patch(path + "/complete")).andExpect(status().isOk())
                .andExpect(jsonPath("$.status").value("COMPLETED"));
        } finally { mvc.perform(delete(path)).andExpect(status().isNoContent()); }
        mvc.perform(get(path)).andExpect(status().isNotFound());
    }
}
