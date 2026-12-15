import { useParams } from 'react-router-dom'
import PlaceholderPage from '../PlaceholderPage'

function RequestMessagesPage() {
  const { id } = useParams()

  return (
    <PlaceholderPage
      title="Mensajes"
      description={`Chat provisional asociado a la solicitud ${id}.`}
    />
  )
}

export default RequestMessagesPage
