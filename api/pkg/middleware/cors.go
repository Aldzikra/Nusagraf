package middleware

import (
	"net/http"
	"strings"

	"github.com/gin-gonic/gin"
)

func CORSMiddleware(allowedOrigin string) gin.HandlerFunc {
	origin := strings.TrimSpace(allowedOrigin)

	return func(c *gin.Context) {
		reqOrigin := c.GetHeader("Origin")
		if origin == "" || origin == "*" {
			if reqOrigin != "" {
				c.Header("Access-Control-Allow-Origin", reqOrigin)
			} else if reqOrigin == origin {
				c.Header("Access-Control-Allow-Origin", "*")
			}
		} else if reqOrigin == origin {
			c.Header("Access-Control-Allow-Origin", reqOrigin)
		}

		c.Header("Vary", "Origin")
		c.Header("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS")
		c.Header("Access-Control-Allow-Headers", "Authorization, Content-Type")
		c.Header("Access-Control-Expose-Headers", "Content-Type")
		c.Header("Access-Control-Max-Age", "86400")

		if c.Request.Method == http.MethodOptions {
			c.AbortWithStatus(http.StatusNoContent)
			return
		}

		c.Next()
	}
}
