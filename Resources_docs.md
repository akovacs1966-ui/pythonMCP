Resources
Resources provide structured access to information that the AI application can retrieve and provide to models as context.
​
How Resources Work
Resources expose data from files, APIs, databases, or any other source that an AI needs to understand context. Applications can access this information directly and decide how to use it - whether that’s selecting relevant portions, searching with embeddings, or passing it all to the model.
Each resource has a unique URI (e.g., file:///path/to/document.md) and declares its MIME type for appropriate content handling.
Resources support two discovery patterns:
Direct Resources - fixed URIs that point to specific data. Example: calendar://events/2024 - returns calendar availability for 2024
Resource Templates - dynamic URIs with parameters for flexible queries. Example:
travel://activities/{city}/{category} - returns activities by city and category
travel://activities/barcelona/museums - returns all museums in Barcelona
Resource Templates include metadata such as title, description, and expected MIME type, making them discoverable and self-documenting.
Protocol operations:
Method	Purpose	Returns
resources/list	List available direct resources	Array of resource descriptors
resources/templates/list	Discover resource templates	Array of resource template definitions
resources/read	Retrieve resource contents	Resource data with metadata
resources/subscribe	Monitor resource changes	Subscription confirmation
​
Example: Getting Travel Planning Context
Continuing with the travel planning example, resources provide the AI application with access to relevant information:
Calendar data (calendar://events/2024) - Checks user availability
Travel documents (file:///Documents/Travel/passport.pdf) - Accesses important documents
Previous itineraries (trips://history/barcelona-2023) - References past trips and preferences
The AI application retrieves these resources and decides how to process them, whether selecting a subset of data using embeddings or keyword search, or passing raw data directly to the model.
In this case, it provides calendar data, weather information, and travel preferences to the model, enabling it to check availability, look up weather patterns, and reference past travel preferences.
Resource Template Examples:
{
  "uriTemplate": "weather://forecast/{city}/{date}",
  "name": "weather-forecast",
  "title": "Weather Forecast",
  "description": "Get weather forecast for any city and date",
  "mimeType": "application/json"
}

{
  "uriTemplate": "travel://flights/{origin}/{destination}",
  "name": "flight-search",
  "title": "Flight Search",
  "description": "Search available flights between cities",
  "mimeType": "application/json"
}
These templates enable flexible queries. For weather data, users can access forecasts for any city/date combination. For flights, they can search routes between any two airports. When a user has input “NYC” as the origin airport and begins to input “Bar” as the destination airport, the system can suggest “Barcelona (BCN)” or “Barbados (BGI)”.
​
Parameter Completion
Dynamic resources support parameter completion. For example:
Typing “Par” as input for weather://forecast/{city} might suggest “Paris” or “Park City”
Typing “JFK” for flights://search/{airport} might suggest “JFK - John F. Kennedy International”
The system helps discover valid values without requiring exact format knowledge.
​
User Interaction Model
Resources are application-driven, giving them flexibility in how they retrieve, process, and present available context. Common interaction patterns include:
Tree or list views for browsing resources in familiar folder-like structures
Search and filter interfaces for finding specific resources
Automatic context inclusion or smart suggestions based on heuristics or AI selection
Manual or bulk selection interfaces for including single or multiple resources
Applications are free to implement resource discovery through any interface pattern that suits their needs. The protocol doesn’t mandate specific UI patterns, allowing for resource pickers with preview capabilities, smart suggestions based on current conversation context, bulk selection for including multiple resources, or integration with existing file browsers and data explorers.