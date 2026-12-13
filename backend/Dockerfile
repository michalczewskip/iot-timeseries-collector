FROM eclipse-temurin:21-jdk-jammy AS builder
WORKDIR /project
COPY . .
RUN cd backend && sh gradlew clean bootJar --no-daemon -Dorg.gradle.jvmargs="-Xmx1024m"

FROM eclipse-temurin:21-jre-jammy
WORKDIR /app
COPY --from=builder /project/backend/build/libs/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
