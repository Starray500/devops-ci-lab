FROM golang:1.27 AS build
ARG VERSION=dev
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -trimpath \
    -ldflags "-s -w -X main.version=${VERSION}" -o /notes-api .

FROM gcr.io/distroless/static-debian13:nonroot
COPY --from=build /notes-api /notes-api
EXPOSE 8080
ENTRYPOINT ["/notes-api"]
