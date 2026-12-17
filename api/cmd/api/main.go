package main

import (
	"log"
	"net/http"

	"github.com/aldzikra/nusagraf/pkg/config"
	"github.com/aldzikra/nusagraf/pkg/database"
	"github.com/gin-gonic/gin"
)

func main() {
	cfg, err := config.Load()
	if err != nil {
		log.Fatalf("failed to load configurations: %v", err)
	}

	pool, err := database.Connect(cfg.DatabaseURL)
	if err != nil {
		log.Fatalf("failed connect to database: %v", err)
	}
	defer pool.Close()

	rt := gin.Default()

	api := rt.Group("/api")
	api.GET("/health", func(ctx *gin.Context) {
		if err := pool.Ping(ctx); err != nil {
			ctx.JSON(http.StatusServiceUnavailable, gin.H{"error": "database unavailable"})
			return
		}
		ctx.JSON(http.StatusOK, gin.H{"message": "ok"})
	})

	if err := rt.Run(":" + cfg.Port); err != nil {
		log.Fatalf("failed to start server: %v", err)
	}

	log.Println("Nusagraf API is ready")
}
