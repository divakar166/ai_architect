# Frontend Architecture — LanguageMaster

## Framework & Platform Choice

**React Native**  
React Native is chosen for this project because it allows us to build a single codebase that can run natively on both iOS and Android platforms. Given our requirement for a mobile-first experience and the limited team size, React Native provides a balance between performance and development efficiency. Additionally, the React Native ecosystem is vibrant, with numerous libraries and tools that can help us achieve our goals.

## State Management

**Zustand**  
Zustand is selected as the state management solution because it offers a simple and performant way to manage global state. Unlike Redux, Zustand does not require boilerplate code and provides better developer ergonomics. It is particularly well-suited for smaller applications and teams, making it an excellent fit for LanguageMaster's MVP scope.

## Routing Strategy

**React Navigation**  
React Navigation is used for routing in our application. The main routes include:

- **Home Screen**: Displays a list of available courses and leaderboards.
- **Lesson Screen**: Provides interactive lessons with spaced repetition.
- **Chat Screen**: Real-time chatbot for conversation practice.
- **Profile Screen**: Allows users to view and edit their profiles.
- **Settings Screen**: Manages account settings and preferences.

Protected routes include the Lesson and Chat screens, which require authentication. Redirect logic ensures that unauthenticated users are redirected to the Login screen.

## API Communication Layer

**Axios**  
Axios is used as the HTTP client for making API calls. The base URL is configured to point to the backend server. Auth headers are injected automatically for authenticated requests. Error handling strategies include retry mechanisms and custom error messages. Loading and error states are managed using React hooks and context.

```javascript
import axios from "axios";

const apiClient = axios.create({
  baseURL: "https://backend-api.example.com",
});

apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error),
);

export default apiClient;
```

## Authentication Flow

1. **Login**: Users enter their credentials, and upon successful validation, a JWT is returned.
2. **Token Storage**: The JWT is stored in `localStorage` to persist the user's session across browser reloads.
3. **Route Protection**: Protected routes check for the presence of a valid token in `localStorage`. If absent, users are redirected to the Login screen.
4. **Token Refresh**: Before each request, the token expiration is checked. If close to expiring, a new token is fetched using a refresh token stored in `localStorage`.
5. **Logout**: Removing the token from `localStorage` and navigating to the Login screen.

## Key Pages & Components

- **Home Screen**:
  - **Components**: CourseList, Leaderboard, UserProfile
  - **Hierarchy**: HomeScreen -> CourseList -> CourseItem -> Leaderboard -> LeaderboardItem -> UserProfile -> ProfileInfo
- **Lesson Screen**:
  - **Components**: LessonContent, SpacedRepetition, Quiz
  - **Hierarchy**: LessonScreen -> LessonContent -> SpacedRepetition -> Card -> Quiz -> Question
- **Chat Screen**:
  - **Components**: ChatMessages, InputField
  - **Hierarchy**: ChatScreen -> ChatMessages -> Message -> InputField -> TextInput

## Performance Strategy

**Code Splitting & Lazy Loading**  
Code splitting is achieved using React.lazy and Suspense to load components on-demand. Critical paths are prioritized, and non-critical modules are loaded lazily. Image optimization is done using the `react-native-fast-image` library. Bundle size targets are set to keep the app lightweight and fast.

**Server-Side Rendering (SSR)**  
For the web version, Next.js is used to enable SSR, improving initial load times and SEO.

## Build, Testing & Deployment

**Build Tool**: Webpack  
**Test Framework**: Jest & React Testing Library  
**CI Pipeline Steps**: Linting, Testing, Code Coverage, Build  
**Deployment Target**: Vercel for web, App Store for mobile

By following this architecture, we ensure a scalable, maintainable, and performant frontend for LanguageMaster, leveraging the strengths of React Native and modern web technologies.
