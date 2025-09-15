# AI Chatbot Feature

## Overview
The AI chatbot provides instant answers to frequently asked questions about the Bharat Skill Platform. It's designed to be a quick and efficient information provider, offering clear, brief answers to user queries.

## Features

### 🤖 Intelligent Responses
- **AI-Powered**: Uses OpenAI GPT-3.5-turbo for intelligent responses
- **Knowledge Base**: Pre-built FAQ and knowledge base for quick answers
- **Fallback System**: Graceful fallback when AI service is unavailable

### 💬 User-Friendly Interface
- **Modern UI**: Clean, responsive chat interface
- **Quick Questions**: Pre-defined common questions for easy access
- **Typing Indicators**: Visual feedback during response generation
- **Minimize/Maximize**: Collapsible chat window
- **Mobile Responsive**: Works seamlessly on all devices

### 🌍 Multi-Language Support
- **English**: Full support with comprehensive responses
- **Hindi**: Complete Hindi translation
- **Tamil & Telugu**: Basic translations included
- **Auto-Detection**: Uses user's language preference

### 📚 Knowledge Base
The chatbot has access to a comprehensive knowledge base covering:

#### General Information
- Platform overview and features
- Course categories and offerings
- Learning paths and progression

#### Practical Questions
- Pricing and payment information
- Certificate and completion details
- Technical requirements and device compatibility
- Access duration and lifetime availability

#### Support & Services
- Help and support channels
- Refund and guarantee policies
- Community features and networking
- Career services and job placement

## Technical Implementation

### Frontend Components
- **Chatbot.tsx**: Main chat interface component
- **knowledgeBase.ts**: FAQ and knowledge base data
- **i18n Integration**: Multi-language support

### Backend Services
- **aiService.js**: AI response generation and fallback logic
- **API Endpoint**: `/api/chatbot` for handling chat requests
- **Knowledge Base Search**: Intelligent search through FAQ data

### API Usage
```javascript
POST /api/chatbot
{
  "message": "What courses do you offer?",
  "language": "en"
}

Response:
{
  "success": true,
  "response": "We offer a wide range of courses in web development, data science, machine learning, cloud computing, and more...",
  "timestamp": "2024-01-15T10:30:00.000Z"
}
```

## Quick Questions Available
1. "What courses do you offer?"
2. "How much do courses cost?"
3. "Do I get a certificate?"
4. "Can I access courses on mobile?"

## Integration Points
- **Home Page**: Available on main landing page
- **Dashboard**: Accessible from user dashboard
- **Global Access**: Floating chat button on all pages

## Configuration

### Environment Variables
```env
OPENAI_API_KEY=your-openai-api-key
```

### Customization
- Modify `src/data/knowledgeBase.ts` to update FAQ content
- Add new languages in `src/i18n/index.ts`
- Customize UI styling in `src/components/Chatbot.tsx`

## Usage Examples

### Common User Queries
- "What is Bharat Skill Platform?"
- "How do I get started?"
- "Are courses free?"
- "Do you offer certificates?"
- "Can I learn on mobile?"
- "What if I need help?"
- "What's your refund policy?"
- "What programming languages do you teach?"

### Response Quality
- **Concise**: 2-3 sentence responses for quick reading
- **Accurate**: Based on platform knowledge and AI enhancement
- **Helpful**: Always provides actionable information
- **Professional**: Maintains friendly, professional tone

## Future Enhancements
- **Voice Input**: Speech-to-text capabilities
- **File Upload**: Support for document-based queries
- **Context Awareness**: Remember conversation history
- **Analytics**: Track common questions and improve responses
- **Integration**: Connect with course enrollment system

## Support
For technical issues or questions about the chatbot implementation, please refer to the main project documentation or contact the development team.

