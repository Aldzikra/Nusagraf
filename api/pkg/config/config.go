package config

import (
	"errors"
	"log"
	"os"

	"github.com/joho/godotenv"
)

type Config struct {
	DatabaseURL, Port, JwtSecret, CORSOrigin           string
	Neo4jURI, Neo4jUser, Neo4jPass                     string
	LLM_BASE_URL, LLM_API_KEY, LLM_MODEL, AIUrlService string
}

func Load() (*Config, error) {
	var err error = godotenv.Load()
	if err != nil {
		log.Println("Warning: .emv not found, using environment variables...")
	}

	var config *Config = &Config{
		DatabaseURL:  os.Getenv("DATABASE_URL"),
		Port:         os.Getenv("PORT"),
		JwtSecret:    os.Getenv("JWT_SECRET"),
		CORSOrigin:   os.Getenv("CORS_ORIGIN"),
		Neo4jURI:     os.Getenv("NEO4J_URI"),
		Neo4jUser:    os.Getenv("NEO4J_USER"),
		Neo4jPass:    os.Getenv("NEO4J_PASSWORD"),
		LLM_BASE_URL: os.Getenv("LLM_BASE_URL"),
		LLM_API_KEY:  os.Getenv("LLM_API_KEY"),
		LLM_MODEL:    os.Getenv("LLM_MODEL"),
		AIUrlService: os.Getenv("AI_SERVICE_URL"),
	}

	if config.Port == "" {
		config.Port = "8000"
	}

	if config.DatabaseURL == "" {
		return nil, errors.New("DATABASE_URL is not set")
	}

	if config.JwtSecret == "" {
		return nil, errors.New("JWT_SECRET is not set")
	}

	if config.AIUrlService == "" {
		return nil, errors.New("AI_SERVICE_URL is not set")
	}

	return config, nil
}
