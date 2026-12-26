import { Component, type ReactNode } from 'react'
import { Card, ErrorBox } from './kit'

/** Bitta sahifadagi xato butun panelni oq ekranga aylantirmasin: menyu joyida qoladi. */
export class Boundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state = { error: null as Error | null }
  static getDerivedStateFromError(error: Error) {
    return { error }
  }
  render() {
    if (!this.state.error) return this.props.children
    return (
      <Card>
        <ErrorBox error={new Error('Sahifani ko‘rsatishda xatolik yuz berdi')} retry={() => this.setState({ error: null })} />
      </Card>
    )
  }
}
