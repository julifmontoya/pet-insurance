I’ve completed the technical test.

The project includes a Django backend with REST endpoints and a Vue 3 frontend built with Vite. The frontend is structured using the Composition API with a clear separation between views, components, routing, and API services.

On the backend, I implemented the core domain logic for claims, including the status workflow:

When a claim is created → PROCESSING
A background process simulates validation (invoice parsing and coverage check)
If valid → IN_REVIEW
From there, it can be approved (APPROVED) or rejected (REJECTED)

For the background processing, I used a lightweight threaded approach to simulate asynchronous behavior, as I considered introducing tools like Celery to be outside the scope of a simple technical test.

Some aspects such as full invoice handling (e.g. file processing) and additional endpoints were intentionally left minimal to keep the focus on the core functionality and architecture.

The frontend includes a simple single-page view (/pets) connected to the API, demonstrating data fetching, component-based design, and clean UI structure.

Please let me know if you’d like me to extend any part of the solution or explain specific decisions.

Best regards,
Julian

[![App Screenshot](assets/screenshot.png)](https://github.com/julifmontoya/pet-insurance/blob/master/Vue.JPG)
