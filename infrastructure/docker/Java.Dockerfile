FROM openjdk:17-slim
WORKDIR /app
COPY DataProcessor.java .
RUN javac DataProcessor.java
CMD ["java", "DataProcessor"]
