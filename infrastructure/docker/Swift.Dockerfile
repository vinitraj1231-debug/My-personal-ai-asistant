FROM swift:5.9
WORKDIR /app
COPY main.swift .
RUN swiftc main.swift -o agent-swift
CMD ["./agent-swift"]
