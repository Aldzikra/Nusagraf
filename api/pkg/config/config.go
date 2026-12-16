package config

import (
	"errors"
	"log"
	"os"

	"github.com/joho/godotenv"
)

type Config struct {
	DatabaseURL, Port, JwtSecret, CORSOrigin string
}

func Load() (*Config, error) {
	var err error = godotenv.Load()
	if err != nil {
		log.Println("Warning: .emv not found, using environment variables...")
	}

	var config *Config = &Config{
		DatabaseURL: os.Getenv("DATABASE_URL"),
		Port:        os.Getenv("PORT"),
		JwtSecret:   os.Getenv("JWT_SECRET"),
		CORSOrigin:  os.Getenv("CORS_ORIGIN"),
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

	return config, nil
}
