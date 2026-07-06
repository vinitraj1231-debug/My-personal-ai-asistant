FROM gcc:latest
RUN apt-get update && apt-get install -y libopencv-dev
WORKDIR /app
COPY vision_service.cpp .
RUN g++ vision_service.cpp -o vision_service `pkg-config --cflags --libs opencv4`
CMD ["./vision_service"]
