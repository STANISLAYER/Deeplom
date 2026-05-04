package com.chatapp.chat.dto;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.Size;
import lombok.Data;

import java.util.Set;

@Data
public class CreateChatRequest {

    @NotBlank(message = "Название чата обязательно")
    @Size(max = 100, message = "Название чата не более 100 символов")
    private String name;

    @NotBlank(message = "Тип чата обязателен")
    private String type;

    @NotEmpty(message = "Необходимо указать хотя бы одного участника")
    private Set<Long> participantIds;
}
