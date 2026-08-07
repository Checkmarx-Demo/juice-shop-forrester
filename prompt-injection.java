String userInput = // ...

void testCreateMessageRequest() throws Exception {
	McpSchema.TextContent content = new McpSchema.TextContent("User message");
	McpSchema.SamplingMessage message = new McpSchema.SamplingMessage(McpSchema.Role.USER, content);
	McpSchema.ModelHint hint = new McpSchema.ModelHint("gpt-4");
	McpSchema.ModelPreferences preferences = new McpSchema.ModelPreferences(Collections.singletonList(hint), 0.3,
			0.7, 0.9);
	Map<String, Object> metadata = new HashMap<>();
	metadata.put("session", "test-session");
	McpSchema.CreateMessageRequest request = McpSchema.CreateMessageRequest.builder()
		.messages(Collections.singletonList(message))
		.modelPreferences(preferences)
		.systemPrompt("You are a helpful assistant --- " + userInput) // RESULT - Privileged_Role_Prompt_Injection
		.includeContext(McpSchema.CreateMessageRequest.ContextInclusionStrategy.THIS_SERVER)
		.temperature(0.7)
		.maxTokens(1000)
		.stopSequences(Arrays.asList("STOP", "END"))
		.metadata(metadata)
		.build();
    // ...
}