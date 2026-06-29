---
name: web-app-investigation
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [investigation, web, frontend, backend, api, network, endpoint, debugging, qa]
    related_skills: []
description: Investigation techniques for discovering backend endpoints, analyzing API interactions, and understanding frontend-server communication in web applications. Essential for integrations, debugging, and security testing.
---

# Web App Investigation

This skill provides systematic techniques for investigating web applications to discover backend endpoints, analyze API interactions, and understand frontend-server communication. It's designed for security researchers, developers debugging integrations, and QA engineers who need to understand how web applications work under the hood.

## Overview

Web applications often have complex communication patterns between frontend and backend. This skill teaches you how to:

1. Identify all network endpoints (including hidden APIs)
2. Analyze request/response patterns
3. Understand form submission flows
4. Discover authentication mechanisms
5. Investigate client-side business logic
6. Document findings for integration or security analysis

This skill is particularly useful for:
- **Integrating third-party services**: Understanding the exact API endpoints and data flows
- **Security testing**: Discovering hidden endpoints and understanding data transmission
- **Debugging frontend integrations**: Solving API endpoint problems quickly
- **API documentation**: Creating accurate API docs from actual usage
- **Testing automation**: Building robust automated tests based on real request patterns

## Prerequisites

- Basic understanding of web concepts (HTTP methods, JSON, APIs)
- Browser toolset available (`browser_navigate`, `browser_snapshot`, `browser_click`, etc.)
- Node.js environment (optional, for advanced analysis scripts)

## Investigation Workflow

Follow this systematic 6-phase workflow for thorough web application investigation:

### Phase 1: Reconnaissance

#### 1.1 Initial Enumeration
```bash
# Base URL and sitemap discovery
browser_navigate(url="https://example.com")
browser_snapshot()
```

#### 1.2 Analyze HTML Structure
```bash
# Look for:
# - Hidden form fields or API endpoints in HTML
# - JavaScript variables with API URLs
# - Data attributes or custom properties
# - Inline scripts or external script tags
browser_vision(question="List all API endpoints, hidden form fields, and data attributes visible in the HTML", annotate=true)
```

#### 1.3 Identify Entry Points
- Main application entry point
- Login/Authentication endpoints
- API base URLs
- Static assets (CSS, JS, images)

### Phase 2: Network Traffic Analysis

#### 2.1 Enable Request/Response Logging
```bash
# This is typically done through browser console or devtools
# Enable network monitoring in browser tools
```

#### 2.2 Categorize Network Requests
```
# Based on URL patterns:
# - Static assets: .css, .js, .png, .jpg
# - API endpoints: /api/, /v1/, /graphql
# - Dynamic content: user-specific data
# - Third-party services: CDN, analytics, auth providers
```

#### 2.3 Analyze Request Headers
```bash
# Focus on:
# - Authorization headers (Bearer tokens, API keys)
# - Content-Type (application/json, multipart/form-data)
# - User-Agent strings
# - Cookie headers and session management
```

### Phase 3: Endpoint Discovery

#### 3.1 Manual Exploration
```bash
# Test common API patterns:
# GET endpoints: /api/users, /api/products, /api/config
# POST endpoints: /api/login, /api/submit, /api/webhooks

# Trigger state changes:
# - Form submissions
# - Button clicks
# - Navigation
# - Search queries

# After each interaction, check for:
# - New network requests
# - Response data
# - Error messages
```

#### 3.2 Script-Based Investigation
```javascript
// Template: Capture all network requests during interactions
async function captureNetworkTraffic() {
  await page.setRequestInterception(true);
  
  page.on('request', (request) => {
    const url = request.url();
    const method = request.method();
    const headers = request.headers();
    
    // Filter for relevant endpoints
    if (shouldLog(url)) {
      console.log(`${method} ${url}`);
      console.log('Headers:', headers);
    }
    
    request.continue();
  });
  
  page.on('response', async (response) => {
    const url = response.url();
    const status = response.status();
    const headers = response.headers();
    
    if (shouldLog(url)) {
      console.log(`Response: ${status} ${url}`);
      
      // Try to parse JSON response
      try {
        const body = await response.json();
        console.log('Body:', JSON.stringify(body, null, 2));
      } catch (e) {
        console.log('Non-JSON response');
      }
    }
  });
}
```

### Phase 4: API Contract Analysis

#### 4.1 Request Payload Investigation
```bash
# Examine request bodies:
# - Form data (application/x-www-form-urlencoded)
# - JSON payloads (application/json)
# - Multipart data (multipart/form-data)
# - File uploads

# Tools to use:
# browser_console(expression="return lastRequest?.postData()")
```

#### 4.2 Response Structure Analysis
```bash
# Document response schemas:
# - Success responses (200, 201)
# - Error responses (400, 401, 404, 500)
# - Pagination information
# - Rate limiting headers

# Key headers to document:
# - Content-Type
# - Cache-Control
# - RateLimit headers
# - CORS headers
```

### Phase 5: Authentication & Security Mechanism Investigation

#### 5.1 Token Flow Analysis
```bash
# Trace token usage:
# 1. Initial login request
# 2. Token storage (localStorage, cookies, etc.)
# 3. Token in subsequent requests (Authorization header, etc.)
# 4. Token refresh/expiration

# Check for:
# - JWT tokens in localStorage
# - Cookie-based sessions
# - API key management
# - OAuth2 flows
```

#### 5.2 CSRF & Security Headers
```bash
# Investigate security measures:
# - CSRF tokens
# - Content-Security-Policy (CSP)
# - X-Frame-Options
# - X-Content-Type-Options
# - Referrer-Policy
```

### Phase 6: Documentation & Scripting

#### 6.1 Create Investigation Reports
```markdown
# Web Application Investigation Report

## Target Application
<URL>

## Discovered Endpoints

### GET Endpoints
| URL | Purpose | Parameters | Example Response |
|-----|---------|------------|------------------|
| `/api/users` | Get user list | page, limit | `{users: [], total: 0}` |
| `/api/products/123` | Get product details | id | `{id: 123, name: "..."}` |

### POST Endpoints
| URL | Purpose | Required Fields | Success Response |
|-----|---------|-----------------|------------------|
| `/api/login` | Authenticate user | username, password | `{token: "..."}` |
| `/api/submit` | Submit form data | field1, field2 | `{success: true}` |

## Authentication Flow
1. Navigate to `/login`
2. Submit credentials
3. Receive JWT token stored in `localStorage.token`
4. Include token in subsequent requests as `Bearer <token>`

## State Management
- Session storage: localStorage
- Request headers include: `Authorization`, `Content-Type`, `X-Requested-With`
- Cookies: sessionid (HTTP-only)

## Security Measures
- CSRF tokens in forms
- Rate limiting: 100 requests/minute per IP
- CORS: restricted to same-origin
- Security headers: CSP, X-Frame-Options

## Known Issues
- Form validation occurs client-side only
- No password complexity requirements
- Error messages disclose too much information

## Investigation Scripts

### Script 1: Network Traffic Logger
```bash
# File: scripts/network-logger.js
// Comprehensive network traffic capture during user interactions
```

### Script 2: API Documentation Generator
```bash
# File: scripts/api-docs-generator.js
// Generate OpenAPI/Swagger docs from discovered endpoints
```

### Script 3: Automation Recorder
```bash
# File: scripts/automation-recorder.js
// Record user interactions for automated testing
```

## Investigation Templates

### Template 1: Endpoint Investigation
```bash
# File: templates/endpoint-investigation.md
# Investigation for: [Endpoint Name]
# URL: [Endpoint URL]
# Method: [HTTP Method]
# Parameters: [Parameter list]
# Headers: [Request/Response headers]
# Request Body: [Example payload]
# Response Body: [Example response]
# Authentication: [How authentication is handled]
```

### Template 2: Security Investigation
```bash
# File: templates/security-investigation.md
# Security Analysis for: [Application]
# Authentication Methods: [List]
# Session Management: [Description]
# CSRF Protection: [Implementation]
# HTTPS Usage: [Yes/No - if no, critical]
# Security Headers: [List and values]
```

## Troubleshooting

### Common Issues

#### Issue: Endpoints Not Appearing in Network Tab
**Cause:** Endpoints may be loaded via WebSocket, fetch API, or as part of a single-page application.
**Solution:**
```bash
# Check for fetch/XHR requests
browser_console(expression="console.log('All fetch calls:', fetch)")

# Monitor for WebSocket connections
browser_console(expression="console.log('WebSocket connections:', ws)")
```

#### Issue: Authentication Failures
**Cause:** Tokens may expire or need specific headers.
**Solution:**
```bash
# Check token storage and expiration
browser_console(expression="() => {
  const token = localStorage.getItem('token');
  console.log('Token:', token);
  console.log('Token age:', Date.now() - localStorage.getItem('tokenTimestamp'));
}")
```

#### Issue: CORS Errors
**Cause:** Browser restriction on cross-origin requests.
**Solution:**
```bash
# Check CORS headers
browser_console(expression="() => {
  return fetch('https://example.com/api/test')
    .then(r => {
      console.log('CORS headers:', r.headers.get('access-control-allow-origin'));
      return r.text();
    });
}")
```

### Investigation Checklist

Use this checklist to ensure thorough investigation:

- [ ] All main pages explored
- [ ] Console errors checked
- [ ] Static assets analyzed
- [ ] API endpoints discovered
- [ ] Authentication flows documented
- [ ] Request/response patterns logged
- [ ] Error handling documented
- [ ] Security mechanisms identified
- [ ] Dependencies and third-party services mapped
- [ ] Documentation generated
- [ ] Automation scripts created

## Advanced Techniques

### 1. Reverse Engineering Build Tools
```bash
# Look for API endpoints in:
# - Webpack bundles (.js, .map files)
# - Build configuration files
# - Package.json scripts
# - Environment variables (.env files)
```

### 2. Browser DevTools Automation
```bash
# Automate network analysis:
# 1. Enable network logging in browser devtools
# 2. Perform typical user actions
# 3. Export network log
# 4. Parse for endpoints and patterns
```

### 3. Static Analysis
```bash
# Use tools like:
# - awesenosis (for Node.js analysis)
# - grep for API URLs in static files
# - Look for service worker files
# - Analyze JavaScript bundles
```

## Security Considerations

- **Rate Limiting**: Respect application's rate limits during investigation
- **Data Privacy**: Don't capture sensitive user data
- **Terms of Service**: Check if scraping/investigation is allowed
- **Access Control**: Use test accounts where available
- **Logging**: Document your investigation activities

## Next Steps

After completing investigation:

1. **Document findings** in structured format
2. **Create automation scripts** based on discovered patterns
3. **Test integration** if you're building a client
4. **Update API documentation**
5. **Share findings** with development team

This skill provides a comprehensive framework for understanding how web applications work from the outside in, enabling you to successfully integrate with, debug, or test any web application regardless of its complexity.

## References

`references/` directory contains:
- `web-app-investigation-terminology.md` - Technical terms and concepts
- `network-analysis-examples.json` - Real-world network traffic examples

`scripts/` directory contains:
- `network-traffic-logger.js` - Capture all network requests/responses
- `api-docs-generator.js` - Generate API documentation from discovered endpoints
- `automation-recorder.js` - Record user interactions for automated testing

`templates/` directory contains:
- `endpoint-investigation.md` - Template for documenting discovered endpoints
- `security-investigation.md` - Template for security analysis
- `network-log-analysis.md` - Template for network log analysis

## Video Tutorial

Watch the comprehensive video tutorial for hands-on demonstration of web application investigation techniques.

## Additional Resources

- Recommended reading: OWASP Testing Guide, Web Security Testing Fundamentals
- Tools: Chrome DevTools, Fiddler, Charles Proxy, Wireshark
- Recommended books: "Web Application Security: A Guide to Building Secure Web Applications"